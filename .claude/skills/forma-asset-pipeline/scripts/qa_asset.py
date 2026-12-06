#!/usr/bin/env python3
"""Test-first QA for one 3D asset: hypotheses written before the build, checked after it.

Usage:
    python3 -I qa_asset.py TESTS.json [--glb MODEL.glb] [--report report.json]
                           [--measurements meas.json] [--out qa.md] [--json]
    python3 -I qa_asset.py TESTS.json --list

The workflow is TDD:
  1. Measure the concept (concept_probe.py, column scans, counts) and write each finding as a
     test in TESTS.json, with the measurement command in "source". Do this BEFORE building.
  2. Run with no GLB: every test is NOT ASSESSED (red). Run on the first build: most FAIL (red).
  3. Build until every gated test is PASS (green). Never edit a test to make it pass: change a
     test only with a new concept measurement or an owner decision, and say so in "history".

Test kinds (field "kind"):
  glb_stat     key from glb_stats (triangles, size_m.1, bounds_min.1, materials.count, ...)
  extent       one axis of the union box of nodes matching "nodes" (regex), in the house frame
               stat: size | min | max | center
  ratio        num / den; each is an extent spec or {"a": spec, "b": spec} meaning a - b
  diff         a - b (distances such as wall face to column centre)
  clusters     node centres of "nodes" grouped along "axis" (gap "gap" m)
               stat: count (number of groups) | median_size | max_size | min_size
  material_rgb base colour of material "material" as sRGB 0-255, compared by Lab dE to "target"
  report       a row of review_asset's report.json: match "group" and "check" (substring);
               uses that row's verdict (PASS / FAIL / NOT ASSESSED)
  measurement  a named value from --measurements (a JSON object written by a measuring script)

Expectation (field "expect"): {"target": v, "tol_pct": p} or {"target": v, "tol": abs}
or {"min": a, "max": b} (either bound may be absent). "report" tests need no expect.

The house frame: the transform of the scene root named by "frame_root" in the file header
(for example "yaw_root") is ignored, so x is the house length, y up, z the depth, whatever
yaw the build used. Axes: x=0, y=1, z=2.

Verdict per test: PASS, FAIL, or NOT ASSESSED (no GLB, no node matched, missing report row
or measurement) with the reason. Overall: FAIL > NOT ASSESSED > PASS over gated tests;
"gate": false tests are INFO and never change the overall verdict.
Exit code: 0 PASS, 1 FAIL, 2 NOT ASSESSED, 3 bad tests file.
"""
import json
import math
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glb_stats  # noqa: E402

AXES = {"x": 0, "y": 1, "z": 2, 0: 0, 1: 1, 2: 2}
IDENT = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


class NotAssessed(Exception):
    pass


# ---------- GLB access ----------

class Model:
    def __init__(self, path, frame_root=None):
        self.path = path
        self.j = glb_stats.read_glb_json(path)
        self.stats = glb_stats.stats(path)
        self.parts = []  # (name, lo, hi) in the house frame
        nodes = self.j.get("nodes", [])
        scene = (self.j.get("scenes") or [{}])[self.j.get("scene", 0)]
        stack = []
        for r in scene.get("nodes", []):
            m = IDENT if (frame_root and nodes[r].get("name") == frame_root) else \
                glb_stats._node_matrix(nodes[r])
            stack.append((r, m))
        while stack:
            idx, world = stack.pop()
            node = nodes[idx]
            if "mesh" in node:
                lo, hi = self._mesh_box(node["mesh"], world)
                if lo:
                    self.parts.append((node.get("name", f"#{idx}"), lo, hi))
            for c in node.get("children", []):
                stack.append((c, glb_stats._mat_mul(world, glb_stats._node_matrix(nodes[c]))))

    def _mesh_box(self, mi, world):
        lo, hi = [math.inf] * 3, [-math.inf] * 3
        for prim in self.j["meshes"][mi]["primitives"]:
            acc = self.j["accessors"][prim["attributes"]["POSITION"]]
            if "min" not in acc or "max" not in acc:
                continue
            for cx in (acc["min"][0], acc["max"][0]):
                for cy in (acc["min"][1], acc["max"][1]):
                    for cz in (acc["min"][2], acc["max"][2]):
                        p = glb_stats._apply(world, [cx, cy, cz])
                        lo = [min(a, b) for a, b in zip(lo, p)]
                        hi = [max(a, b) for a, b in zip(hi, p)]
        return (lo, hi) if lo[0] != math.inf else (None, None)

    def match(self, pattern):
        rx = re.compile(pattern)
        hits = [p for p in self.parts if rx.search(p[0])]
        if not hits:
            raise NotAssessed(f"no mesh node matches /{pattern}/")
        return hits


def extent(model, spec):
    hits = model.match(spec["nodes"])
    ax = AXES[spec.get("axis", "x")]
    lo = min(h[1][ax] for h in hits)
    hi = max(h[2][ax] for h in hits)
    stat = spec.get("stat", "size")
    return {"size": hi - lo, "min": lo, "max": hi, "center": (lo + hi) / 2}[stat]


def value(model, spec):
    """An extent spec, or {"a": spec, "b": spec} for the difference a - b."""
    if "a" in spec and "b" in spec:
        return value(model, spec["a"]) - value(model, spec["b"])
    return extent(model, spec)


def clusters(model, spec):
    hits = model.match(spec["nodes"])
    ax = AXES[spec.get("axis", "x")]
    gap = float(spec.get("gap", 0.01))
    cs = sorted((h[1][ax] + h[2][ax]) / 2 for h in hits)
    groups = [[cs[0]]]
    for v in cs[1:]:
        if v - groups[-1][-1] > gap:
            groups.append([v])
        else:
            groups[-1].append(v)
    sizes = [len(g) for g in groups]
    stat = spec.get("stat", "count")
    if stat == "count":
        return len(groups)
    return {"median_size": statistics.median(sizes), "max_size": max(sizes),
            "min_size": min(sizes)}[stat]


def srgb_to_lab(rgb):
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(float(c)) for c in rgb)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return [116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))]


def linear_to_srgb255(c):
    c = max(0.0, min(1.0, c))
    s = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return round(s * 255)


def material_rgb(model, name):
    for m in model.j.get("materials", []):
        if m.get("name") == name:
            f = m.get("pbrMetallicRoughness", {}).get("baseColorFactor", [1, 1, 1, 1])
            return [linear_to_srgb255(v) for v in f[:3]]
    raise NotAssessed(f"no material named {name!r}")


# ---------- evaluation ----------

def need_model(ctx):
    if ctx["model"] is None:
        raise NotAssessed(ctx["model_reason"])
    return ctx["model"]


def measure(test, ctx):
    k = test["kind"]
    if k == "glb_stat":
        s = need_model(ctx).stats
        cur = s
        for part in test["key"].split("."):
            if part == "count" and isinstance(cur, list):
                cur = len(cur)
            elif isinstance(cur, list):
                cur = cur[int(part)]
            else:
                if part not in cur or cur[part] is None:
                    raise NotAssessed(f"glb_stats has no {test['key']}")
                cur = cur[part]
        return float(cur)
    if k == "extent":
        return extent(need_model(ctx), test)
    if k == "ratio":
        m = need_model(ctx)
        den = value(m, test["den"])
        if den == 0:
            raise NotAssessed("denominator is 0")
        return value(m, test["num"]) / den
    if k == "diff":
        m = need_model(ctx)
        return value(m, test["a"]) - value(m, test["b"])
    if k == "clusters":
        return float(clusters(need_model(ctx), test))
    if k == "material_rgb":
        rgb = material_rgb(need_model(ctx), test["material"])
        la, lb = srgb_to_lab(rgb), srgb_to_lab(test["target"])
        test.setdefault("_note", f"model sRGB {rgb} vs target {test['target']}")
        return math.dist(la, lb)
    if k == "measurement":
        if ctx["measurements"] is None:
            raise NotAssessed("no --measurements file")
        if test["name"] not in ctx["measurements"]:
            raise NotAssessed(f"measurement {test['name']!r} not in the file")
        return float(ctx["measurements"][test["name"]])
    raise ValueError(f"unknown kind {k!r}")


def judge(value, exp):
    if "target" in exp:
        t = float(exp["target"])
        tol = float(exp["tol"]) if "tol" in exp else abs(t) * float(exp.get("tol_pct", 10)) / 100
        ok = abs(value - t) <= tol
        dev = f"{(value - t) / t * 100:+.1f}%" if t else f"{value - t:+.4g}"
        return ok, f"target {t:g} ± {tol:.4g}", dev
    lo, hi = exp.get("min"), exp.get("max")
    ok = (lo is None or value >= lo) and (hi is None or value <= hi)
    rng = f"[{'' if lo is None else lo}, {'' if hi is None else hi}]"
    return ok, rng, ""


def run_report_test(test, ctx):
    rep = ctx["report"]
    if rep is None:
        raise NotAssessed(ctx["report_reason"])
    rows = [r for r in rep.get("rows", rep.get("checks", []))
            if r.get("group") == test["group"] and test["check"] in str(r.get("check", ""))]
    if not rows:
        raise NotAssessed(f"report has no row {test['group']} / {test['check']!r}")
    r = rows[0]
    v = str(r.get("verdict", "")).upper()
    if v not in ("PASS", "FAIL", "NOT ASSESSED"):
        raise NotAssessed(f"report row verdict is {v!r} (INFO rows cannot gate)")
    if v == "NOT ASSESSED":
        raise NotAssessed(f"report: {r.get('note', '')}")
    return v == "PASS", str(r.get("value", "")), str(r.get("threshold", "")), str(r.get("note", ""))


def evaluate(tests_doc, ctx):
    out = []
    for t in tests_doc["tests"]:
        row = {"id": t["id"], "gate": t.get("gate", True), "hypothesis": t.get("hypothesis", ""),
               "source": t.get("source", "")}
        try:
            if t["kind"] == "report":
                ok, val, thr, note = run_report_test(t, ctx)
                row.update(verdict="PASS" if ok else "FAIL", value=val, expect=thr, dev=note)
            else:
                v = measure(t, ctx)
                ok, thr, dev = judge(v, t["expect"])
                row.update(verdict="PASS" if ok else "FAIL", value=f"{v:.4g}", expect=thr,
                           dev=(dev + (" " + t["_note"] if "_note" in t else "")).strip())
        except NotAssessed as e:
            row.update(verdict="NOT ASSESSED", value="", expect="", dev=str(e))
        out.append(row)
    gated = [r["verdict"] for r in out if r["gate"]]
    overall = "FAIL" if "FAIL" in gated else ("NOT ASSESSED" if "NOT ASSESSED" in gated else "PASS")
    return overall, out


def validate(doc):
    errs = []
    ids = set()
    for i, t in enumerate(doc.get("tests", [])):
        for f in ("id", "kind", "hypothesis", "source"):
            if not t.get(f):
                errs.append(f"test {i}: missing {f}")
        if t.get("id") in ids:
            errs.append(f"duplicate id {t.get('id')}")
        ids.add(t.get("id"))
        if t.get("kind") != "report" and "expect" not in t:
            errs.append(f"{t.get('id')}: missing expect")
    if not doc.get("tests"):
        errs.append("no tests")
    return errs


def render_md(doc, overall, rows, ctx):
    lines = [f"# QA: {doc.get('asset', '?')}", "",
             f"**Overall: {overall}** (FAIL > NOT ASSESSED > PASS over gated tests)", "",
             f"GLB: `{ctx['glb'] or '-'}` · report: `{ctx['report_path'] or '-'}` · "
             f"measurements: `{ctx['meas_path'] or '-'}`", "",
             "| id | verdict | value | expect | deviation / reason | gate |",
             "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['id']} | {r['verdict']} | {r['value']} | {r['expect']} | "
                     f"{r['dev']} | {'yes' if r['gate'] else 'info'} |")
    na = [r for r in rows if r["verdict"] == "NOT ASSESSED" and r["gate"]]
    if na:
        lines += ["", "Not assessed (gated): " + "; ".join(f"{r['id']} ({r['dev']})" for r in na)]
    return "\n".join(lines) + "\n"


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tests")
    ap.add_argument("--glb")
    ap.add_argument("--report")
    ap.add_argument("--measurements")
    ap.add_argument("--out")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    try:
        with open(a.tests) as fh:
            doc = json.load(fh)
    except (OSError, ValueError) as e:
        print(f"bad tests file: {e}", file=sys.stderr)
        return 3
    errs = validate(doc)
    if errs:
        print("bad tests file:\n  " + "\n  ".join(errs), file=sys.stderr)
        return 3
    if a.list:
        for t in doc["tests"]:
            print(f"{t['id']}: {t['hypothesis']}  [source: {t['source']}]")
        return 0
    ctx = {"glb": a.glb, "report_path": a.report, "meas_path": a.measurements,
           "model": None, "model_reason": "no --glb given (red: nothing built yet)",
           "report": None, "report_reason": "no --report given",
           "measurements": None}
    if a.glb:
        try:
            ctx["model"] = Model(a.glb, doc.get("frame_root"))
        except (OSError, glb_stats.GlbError, KeyError, ValueError) as e:
            ctx["model_reason"] = f"cannot read GLB: {e}"
    if a.report:
        try:
            with open(a.report) as fh:
                ctx["report"] = json.load(fh)
        except (OSError, ValueError) as e:
            ctx["report_reason"] = f"cannot read report: {e}"
    if a.measurements:
        try:
            with open(a.measurements) as fh:
                ctx["measurements"] = json.load(fh)
        except (OSError, ValueError) as e:
            print(f"cannot read measurements: {e}", file=sys.stderr)
    overall, rows = evaluate(doc, ctx)
    if a.json:
        print(json.dumps({"overall": overall, "tests": rows}, indent=2, ensure_ascii=False))
    else:
        md = render_md(doc, overall, rows, ctx)
        print(md)
        if a.out:
            with open(a.out, "w") as fh:
                fh.write(md)
    return {"PASS": 0, "FAIL": 1, "NOT ASSESSED": 2}[overall]


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

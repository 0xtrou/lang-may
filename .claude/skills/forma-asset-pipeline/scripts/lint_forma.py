#!/usr/bin/env python3
"""Lint a generated .forma file BEFORE exporting it. Catches the build faults that cost
review rounds in M1a, so the reviewer never sees them.

Usage:
    python3 -I lint_forma.py asset.forma [--min-segs 8] [--allow-low-segs NAME ...]

Checks (one line each, then a verdict):
  statements   Forma accepts at most 4096. Over 4096 = FAIL (the export writes no GLB, and a build
               that ignores the error ships the previous GLB). Over 3800 = WARN.
  inst twice   the same proto passed to inst() twice. Instance sets are named after their proto,
               so the later set silently replaced the earlier one (49 rice clumps collapsed;
               the trellis edge lumps vanished). FAIL.
  redefined    a name assigned twice. FAIL when it sits between two inst() calls of that name;
               otherwise WARN (rice lv1 v7 reuses `_mo` as a temporary after its inst set).
  inst proto   `inst(_p, ...)` whose proto `_p` is never defined. FAIL.
  low segs     revolve/cyl/cone/frustum/sphere/torus/tube/pipe/arc_tube/helix with segs < --min-segs.
               The 4-sided rice grains looked like cubes up close. FAIL, unless the assigned name
               is listed in --allow-low-segs (say why in the task log). bevel(..., segs=N) is
               not checked: it is a rounding count, not a cross-section.
  hcyl         cyl(..., axis=x|y, at=(x, y, z)) with z != 0: Forma ignores z for horizontal
               cylinders and uses z0, so the bar lands on the ground. Use kit_lib.hcyl(). FAIL.
  error text   a line containing "ERR" (an error pasted into the file). FAIL.

Exit: 0 PASS (warnings allowed), 1 FAIL, 2 NOT ASSESSED (file unreadable or empty).
"""
import argparse
import re
import sys

PRIMS = r"(revolve|cyl|cylinder|cone|frustum|sphere|torus|tube|pipe|arc_tube|helix)"


def call_spans(line, name_re):
    """Yield (name, argument text) for each call of a matching function, respecting parentheses."""
    for m in re.finditer(r"\b" + name_re + r"\s*\(", line):
        depth, i = 1, m.end()
        while i < len(line) and depth:
            depth += {"(": 1, ")": -1}.get(line[i], 0)
            i += 1
        yield m.group(1), line[m.end():i - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("forma")
    ap.add_argument("--min-segs", type=int, default=8)
    ap.add_argument("--allow-low-segs", nargs="*", default=[])
    a = ap.parse_args()
    try:
        lines = open(a.forma, encoding="utf-8").read().splitlines()
    except OSError as e:
        print(f"NOT ASSESSED: cannot read {a.forma}: {e}")
        return 2
    stmts = [(i + 1, l) for i, l in enumerate(lines) if l.strip() and not l.strip().startswith("#")]
    if not stmts:
        print(f"NOT ASSESSED: {a.forma} has no statements")
        return 2
    fails, warns = [], []
    n = len(stmts)
    if n > 4096:
        fails.append(f"statements {n} > 4096: Forma will refuse the file; batch repeats with inst sets")
    elif n > 3800:
        warns.append(f"statements {n} (limit 4096)")
    defined, redefs = {}, {}
    for ln, l in stmts:
        m = re.match(r"\s*([A-Za-z_][A-Za-z_0-9]*)\s*=", l)
        if m:
            name = m.group(1)
            if name in defined:
                redefs.setdefault(name, []).append(ln)
            else:
                defined[name] = ln
    insts = {}
    for ln, l in stmts:
        for pm in re.finditer(r"\binst\(\s*([A-Za-z_][A-Za-z_0-9]*)", l):
            insts.setdefault(pm.group(1), []).append(ln)
    for name, lns in insts.items():
        if len(lns) > 1:
            fails.append(f"lines {lns}: proto '{name}' instanced more than once; inst sets are named after "
                         "their proto, so the later set replaces the earlier one (rice clumps collapsed)")
    for name, lns in redefs.items():
        msg = f"line {lns[0]}: '{name}' redefined (first at line {defined[name]})"
        if name in insts and any(i > lns[0] for i in insts[name]) and any(i < lns[0] for i in insts[name]):
            fails.append(msg + " between two inst() calls; give every proto a unique name")
        else:
            warns.append(msg + "; harmless as a temporary, but use a unique name")
    for ln, l in stmts:
        for pm in re.finditer(r"\binst\(\s*([A-Za-z_][A-Za-z_0-9]*)", l):
            if pm.group(1) not in defined or defined[pm.group(1)] > ln:
                fails.append(f"line {ln}: inst of '{pm.group(1)}' before or without its definition")
        if "ERR" in l:
            fails.append(f"line {ln}: contains 'ERR'")
        owner = (re.match(r"\s*([A-Za-z_][A-Za-z_0-9]*)\s*=", l) or [None, ""])[1]
        low = []
        for fn, args in call_spans(l, PRIMS):
            s = re.search(r"\bsegs\s*=\s*(\d+)", args)
            if s and int(s.group(1)) < a.min_segs:
                low.append(f"{fn}(segs={s.group(1)})")
            if fn in ("cyl", "cylinder") and re.search(r"axis\s*=\s*[xy]\b", args):
                at = re.search(r"at\s*=\s*\(([^)]*)\)", args)
                if at:
                    parts = [p.strip() for p in at.group(1).split(",")]
                    try:
                        if len(parts) == 3 and abs(float(parts[2])) > 1e-9:
                            fails.append(f"line {ln}: horizontal {fn} with at z={parts[2]}: Forma ignores it; use hcyl()")
                    except ValueError:
                        warns.append(f"line {ln}: horizontal {fn} with a computed at=; check it uses z0")
        if low and owner not in a.allow_low_segs:
            fails.append(f"line {ln} ({owner or 'unnamed'}): {', '.join(low)} < {a.min_segs} sides")
    for w in warns:
        print("WARN  " + w)
    for f in fails[:60]:
        print("FAIL  " + f)
    if len(fails) > 60:
        print(f"FAIL  ... and {len(fails) - 60} more")
    verdict = "FAIL" if fails else "PASS"
    print(f"{verdict}: {a.forma}: {n} statements, {len(fails)} failures, {len(warns)} warnings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

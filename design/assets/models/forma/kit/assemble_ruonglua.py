"""Assembles struct_ruonglua_lv1 ONLY from kit components (kit_lib functions) with place() transforms. No new shapes.
Forma has no `load`, so the kit text is re-emitted with transformed positions/rotations and suffixed part names.
Usage: python3 -I assemble_ruonglua.py [full|green] > struct_ruonglua_lv1_kit.forma
"""
import math, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K

MODE = sys.argv[1] if len(sys.argv) > 1 else "full"
TUP = re.compile(r"\(([-\d\.]+), ([-\d\.]+), ([-\d\.]+)\)")


def xf_list(txt, tx, ty, tz, th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    return TUP.sub(lambda m: "(%.3f, %.3f, %.3f)" % (float(m[1]) * c - float(m[2]) * s + tx, float(m[1]) * s + float(m[2]) * c + ty, float(m[3]) + tz), txt)


def rot_list(txt, th):
    return TUP.sub(lambda m: "(%s, %s, %.3f)" % (m[1], m[2], float(m[3]) + th), txt)


def place(text, sfx, tx=0.0, ty=0.0, tz=0.0, th=0.0, group_prefix="struct_ruonglua_lv1", grp=None):
    out = []
    # unique proto names per placement: Forma keys instance sets by proto name, so reuse would overwrite earlier placements
    for pn in set(re.findall(r"^(_\w+) = ", text, re.M)):
        text = re.sub(r"(?<![\w])" + re.escape(pn) + r"(?![\w])", f"{pn}_{sfx}", text)
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        name = line.split(" = ")[0]
        if "inst(" in line:
            m = re.search(r"at=\[(.*?)\](?=, (?:rot|scale|group))", line)
            line = line.replace(m.group(0), "at=[" + xf_list(m.group(1), tx, ty, tz, th) + "]")
            if "rot=[" in line:
                m = re.search(r"rot=\[(.*?)\](?=, (?:scale|group))", line)
                line = line.replace(m.group(0), "rot=[" + rot_list(m.group(1), th) + "]")
            elif th:
                line = line.replace("group=", "rot=[" + ", ".join(["(0, 0, %.3f)" % th] * 1) + "], group=") if False else line
        elif not name.startswith("_") and " | mat(" in line:
            line = line.replace(" | mat(", f" | rot(0, 0, {th:.3f}) | move({tx:.3f}, {ty:.3f}, {tz:.3f}) | mat(", 1)
        if not name.startswith("_"):
            line = re.sub(r"^(\w+) = ", lambda m: f"{m.group(1)}_{sfx} = ", line, count=1)
        gname = grp or (f"{group_prefix}/base" if not sfx.startswith("k") else group_prefix)
        line = re.sub(r'group\("[^"]*"\)', f'group("{gname}")', line)
        out.append(line)
    return "\n".join(out)


HALF = 0.34         # inner half-extent of the paddy
BASE_Z = 0.065      # bund sits on the cake slab (0.07 thick, rim peeks out 1-2 cm)
CAKE = 1.00
out = ["# struct_ruonglua_lv1 assembled from kit (assemble_ruonglua.py), 7x7 clumps."]
out.append(place(K.kit_nen_banh_dat(CAKE), "nen"))
# water bed + water sheet
step = 0.096
cols = [(-3 + i) * step for i in range(7)]
grid = [(x, y) for x in cols for y in cols]
out.append(place(K.kit_mat_nuoc(2 * HALF), "nuoc", tz=0.045))
# bund: 4 straights + 4 corners
L = 2 * HALF
for k, (cx, cy, th) in enumerate(((0, -(HALF + 0.055), 0), (HALF + 0.055, 0, 90), (0, HALF + 0.055, 180), (-(HALF + 0.055), 0, 270))):
    out.append(place(K.kit_bo_dat_thang(L), f"bt{k}", cx, cy, BASE_Z, th))
for k, (cx, cy, th) in enumerate(((HALF, -HALF, 270), (HALF, HALF, 0), (-HALF, HALF, 90), (-HALF, -HALF, 180))):
    out.append(place(K.kit_bo_dat_goc(), f"bg{k}", cx, cy, BASE_Z, th))
# clumps: 7x7 brush clumps, 3 variants rotated at random
for i, (x, y) in enumerate(grid):
    v = "abc"[int(K.h(i, 3) * 3) % 3]
    out.append(place(K.clump(v, f"khom_{v}"), f"k{i}", x + (K.h(i, 1) - 0.5) * 0.012, y + (K.h(i, 2) - 0.5) * 0.012, 0.097, 360 * K.h(i, 4)))
# ripe ears on ~55% of clumps (ready_overlay), stake, big-leaf plants
if MODE != "green":
    for i, (x, y) in enumerate(grid):
        if K.h(i, 30) < 0.32:
            for e in range(2):
                out.append(place(K.kit_bong_lua_chin(), f"ear{i}_{e}", x, y, 0.097 + 0.02, 360 * K.h(i * 7 + e, 31), grp="struct_ruonglua_lv1/ready_overlay"))
out.append(place(K.kit_coc_tre(), "coc", HALF + 0.045, HALF + 0.045, BASE_Z + 0.115))
for k, (px, py, ph) in enumerate(((-HALF - 0.065, -HALF - 0.065, 40), (-HALF - 0.065, HALF + 0.065, 80), (0.0, HALF + 0.07, 15), (-HALF - 0.07, 0.05, 130))):
    out.append(place(K.kit_cay_la_to(), f"lato{k}", px, py, BASE_Z + 0.115, ph))
out.append("")
print("\n".join(out))

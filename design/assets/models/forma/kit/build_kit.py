"""Builds kit .forma/.glb and 45-degree previews next to concept crops. Needs forma-3d + three + playwright in WORK dir.
Usage: python3 -I build_kit.py WORK_DIR   (WORK_DIR holds node_modules/forma-3d, three, viewk.html, shotk.js)
"""
import subprocess, sys, os, json, struct, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
W = sys.argv[1]
OUT = os.path.dirname(os.path.abspath(__file__))


def run(cmd, **kw):
    return subprocess.run(cmd, shell=True, cwd=W, capture_output=True, text=True, **kw)


def build(name, text, tag=None):
    tag = tag or name
    fp = os.path.join(OUT, name + ".forma")
    open(fp, "w").write(text + "\n")
    r = run(f"npx forma-3d eval --scene --strict --out {OUT}/{name}.glb {fp}")
    first = (r.stdout + r.stderr).strip().split("\n")[0][:200]
    return first


def tris(glb):
    b = open(glb, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L])
    t = 0
    for n in j["nodes"]:
        m = n.get("mesh")
        if m is not None:
            t += j["accessors"][j["meshes"][m]["primitives"][0]["indices"]]["count"] // 3
    return t


def shot(glb, out, d, ty, az=45, el=30):
    run(f"cp {glb} model.glb")
    r = run(f"NODE_PATH=$(npm root -g) node shotk.js . {d} {ty} {az} {el} {out}")
    return r


KITS = {
    "kit_la_lua": K.kit_la_lua, "kit_khom_lua_xanh": K.kit_khom_lua_xanh, "kit_bo_dat_thang": K.kit_bo_dat_thang,
    "kit_bo_dat_goc": K.kit_bo_dat_goc, "kit_da_rap": K.kit_da_rap, "kit_cuc_dat": K.kit_cuc_dat, "kit_nen_banh_dat": K.kit_nen_banh_dat,
    "kit_mat_nuoc": K.kit_mat_nuoc, "kit_reu_tham": K.kit_reu_tham, "kit_bui_co": K.kit_bui_co,
    "kit_cay_la_to": K.kit_cay_la_to, "kit_bong_lua_chin": K.kit_bong_lua_chin,
}

if __name__ == "__main__":
    for k, fn in KITS.items():
        first = build(k, fn())
        print(k, first, tris(f"{OUT}/{k}.glb") if os.path.exists(f"{OUT}/{k}.glb") else "NO GLB")

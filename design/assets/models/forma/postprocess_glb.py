"""Adds an EMPTY node `fx_anchor` (no mesh) under the root node of a Forma GLB, at (0, 0.3, 0) in Y-up metres.
Usage: python3 -I postprocess_glb.py in.glb out.glb
"""
import json, struct, sys

src, dst = sys.argv[1], sys.argv[2]
b = open(src, "rb").read()
jl = struct.unpack("<I", b[12:16])[0]
j = json.loads(b[20:20 + jl])
rest = b[20 + jl:]
root = j["scenes"][0]["nodes"][0]
j["nodes"].append({"name": "fx_anchor", "translation": [0.0, 0.3, 0.0]})
j["nodes"][root].setdefault("children", []).append(len(j["nodes"]) - 1)
js = json.dumps(j, separators=(",", ":")).encode()
js += b" " * ((4 - len(js) % 4) % 4)
total = 12 + 8 + len(js) + len(rest)
open(dst, "wb").write(b[:8] + struct.pack("<I", total) + struct.pack("<I", len(js)) + b"JSON" + js + rest)

#!/bin/bash
# DEBUG ONLY (not a deliverable): build the house without the roof (deck, tiles, rake, ridge) to test whether the door texture variation comes from the roof's sun shadow.
# usage: debug_noroof.sh OUTDIR   (same NHA_* env as build_nha.sh)
set -euo pipefail
OUT=$1; K=$(cd "$(dirname "$0")" && pwd)
python3 -I $K/assemble_nha.py | grep -vE '^(rfdeck|rbdeck|tile[a-z0-9]*|rakef|rakeb|ridge) = ' > $OUT/nha.forma
$K/forma_eval.sh $OUT/nha.forma $OUT/nha_flat.glb $OUT/eval.log
python3 -I $K/texture_glb.py $OUT/nha_flat.glb $OUT/nha_raw.glb --pitch ${NHA_PITCH:-26} | tail -1
python3 -I $K/yaw_glb.py $OUT/nha_raw.glb $OUT/struct_nhabagian_lv1.glb 66 1.0

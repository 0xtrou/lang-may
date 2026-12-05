#!/bin/bash
# usage: build_nha.sh OUTDIR YAW_DEG   -> OUTDIR/struct_nhabagian_lv1.glb (Forma build, strict, then yawed to the concept view)
set -euo pipefail
OUT=$1; YAW=${2:-66}
K=$(cd "$(dirname "$0")" && pwd)
python3 -I $K/assemble_nha.py > $OUT/nha.forma
$K/forma_eval.sh $OUT/nha.forma $OUT/nha_raw.glb $OUT/eval.log
cp $OUT/nha_raw.glb $OUT/nha_flat.glb
if [ "${NHA_TEXTURE:-1}" = 1 ]; then python3 -I $K/texture_glb.py $OUT/nha_flat.glb $OUT/nha_raw.glb --pitch ${NHA_PITCH:-24} | tail -1; fi    # aged procedural textures (item 9); NHA_TEXTURE=0 gives the flat colours
python3 -I $K/yaw_glb.py $OUT/nha_raw.glb $OUT/struct_nhabagian_lv1.glb $YAW ${NHA_STRETCH:-1.5}

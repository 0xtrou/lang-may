#!/bin/bash
# usage: build_nha.sh OUTDIR YAW_DEG   -> OUTDIR/struct_nhabagian_lv1.glb (Forma build, strict, then yawed to the concept view)
set -e
OUT=$1; YAW=${2:-20}
K=$(cd "$(dirname "$0")" && pwd)
python3 -I $K/assemble_nha.py > $OUT/nha.forma
npx forma-3d eval --scene --strict --out $OUT/nha_raw.glb $OUT/nha.forma 2>&1 | tee $OUT/eval.log | head -2 | cut -c1-120
if grep -q "^ERR" $OUT/eval.log; then exit 1; fi
python3 -I $K/yaw_glb.py $OUT/nha_raw.glb $OUT/struct_nhabagian_lv1.glb $YAW

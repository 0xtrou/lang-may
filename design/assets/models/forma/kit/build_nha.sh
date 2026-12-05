#!/bin/bash
# usage: build_nha.sh OUTDIR YAW_DEG   -> OUTDIR/struct_nhabagian_lv1.glb (Forma build, strict, then yawed to the concept view)
set -euo pipefail
OUT=$1; YAW=${2:-66}
K=$(cd "$(dirname "$0")" && pwd)
python3 -I $K/assemble_nha.py > $OUT/nha.forma
$K/forma_eval.sh $OUT/nha.forma $OUT/nha_raw.glb $OUT/eval.log
python3 -I $K/yaw_glb.py $OUT/nha_raw.glb $OUT/struct_nhabagian_lv1.glb $YAW ${NHA_STRETCH:-1.05}

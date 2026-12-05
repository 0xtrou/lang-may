#!/bin/bash
# usage: build_ruong_tripo.sh LV(2|3) OUTDIR   -> OUTDIR/struct_ruonglua_lvN_v3.forma/.glb (Forma build + Tripo prop merged, D-024/D-021)
set -euo pipefail
LV=$1; OUT=$2
# lint exceptions: 6-sided bank lumps _bump and _ilobe (rice lv1 v7, lv2, lv3), SKILL log
export LINT_ALLOW="_bump _ilobe"
K=$(cd "$(dirname "$0")" && pwd); M=$K/..
python3 -I $K/assemble_rice.py full $LV > $OUT/lv${LV}_forma.forma
$K/forma_eval.sh $OUT/lv${LV}_forma.forma $OUT/lv${LV}_forma.glb $OUT/eval.log
if [ "$LV" = 3 ]; then
  # scarecrow: Forma (x -0.14, y -0.28, mud z 0.108) -> glTF (x, z, -y); scale 0.48, sunk 0.09 below the mud, yaw 200 to face the iso camera
  python3 -I $K/merge_glb.py $OUT/lv3_forma.glb $M/tripo/ruong_bunhin_v1.glb $OUT/struct_ruonglua_lv3_v3.glb tripo_bunhin -0.11 0.075 0.25 ${YAW_BN:-200} 0.624 0.5
else
  # scoop: leaning on the front-left bank top (Forma x -0.15, y -0.455, wall top z 0.17) -> glTF (-0.15, 0.17, 0.455); handle 0.26
  python3 -I $K/merge_glb.py $OUT/lv2_forma.glb $M/tripo/ruong_gau_v1.glb $OUT/struct_ruonglua_lv2_v3.glb tripo_gau -0.15 0.17 0.455 ${YAW_GAU:-0} 0.26 0.5
fi

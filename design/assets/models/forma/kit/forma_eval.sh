#!/usr/bin/env bash
# usage: forma_eval.sh IN.forma OUT.glb LOG   -> Forma 0.4.5 strict scene export; non-zero exit on any failure or any ERR line (never ships an old GLB)
set -euo pipefail
IN=$1; OUT=$2; LOG=$3
rm -f "$OUT"
if ! npx forma-3d@0.4.5 eval --scene --strict --out "$OUT" "$IN" > "$LOG" 2>&1; then
  head -5 "$LOG" | cut -c1-200; echo "forma_eval: FAILED ($IN)" >&2; exit 1
fi
if grep -q "^ERR" "$LOG"; then head -5 "$LOG" | cut -c1-200; echo "forma_eval: ERR in $IN" >&2; exit 1; fi
[ -s "$OUT" ] || { echo "forma_eval: no output GLB for $IN" >&2; exit 1; }
head -2 "$LOG" | cut -c1-120

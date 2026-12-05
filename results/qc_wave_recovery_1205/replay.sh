#!/bin/bash
set -euo pipefail
r=/srv/opentallas-scratch2/claude
src=$r/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204
plan=$src/physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002p.json
output=$1
providers=$2
for m in qfd_dv_s8x_btab qfd_dv_s8x_prog; do
 d="$output/routed/$m/c0"
 mkdir -p "$d"
 for suffix in .lef _tt.lib _ff.lib; do ln "$providers/$m/$m$suffix" "$d/"; done
 ln "$providers/$m/provenance.json" "$providers/$m/gates.json" "$d/"
 printf '{"counted":true,"host":"epyc8","job":"COUNTED CODEX-AK source recovery"}\n' > "$d/meta.json"
done
python3 -I "$r/rt/current/tools/autopilot/prov_view.py" make --src "$src" --plan "$plan" --type sle_su_c --routed "$output/routed" --out "$output/overlay"
jq -e '.status=="FINAL" and ([.children[].source]==["signed","signed"])' "$output/overlay/provisional_views.json"

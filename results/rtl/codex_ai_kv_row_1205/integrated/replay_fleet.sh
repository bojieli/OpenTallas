#!/bin/bash
set -euo pipefail
b=/srv/opentallas-scratch2/claude
w=/dev/shm/CODEX-P
d=$b/CODEX-AI/row
pd=physical/die_plan/qwen_kvsys/plan_of_record
plan=$pd/plan_row_KV-DIEPLAN.json
base=$b/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204
# The elaboration and R8 receipt are for this exact row. Copy inputs only.
cp --reflink=auto "$w/strict1/bind/"{asbuilt.json,provenance_elab.json,asbuilt_sources.json,r8_derived.json,elab_port_width.json} "$d/bind/"
env OT_REPO_ROOT="$d/view" OT_RST_COPIES_MAX=64 OT_WIREPIPE=0 OT_LANE=CODEX-AI PYTHONDONTWRITEBYTECODE=1 OT_PLAN_ROOT="$d/view/$pd" OT_BIND_YOSYS="$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys" OT_SIGNED_VIEW_SHA="$d/view/$pd/signed_view_sha_kv.json" \
bwrap --ro-bind / / --bind "$d" "$d" --tmpfs /tmp --dev-bind /dev /dev --proc /proc \
 --overlay-src "$base" --overlay-src "$b/KV-DIEPLAN-D/gate_d2/.cow-upper" --overlay-src "$b/KV-DIEPLAN-E/e2e2/tree" --ro-overlay "$d/view" \
 --ro-bind "$w/rt/tools" "$d/view/tools" --ro-bind "$w/allreset2.json" "$d/view/$plan" \
 --ro-bind "$w/gate3/.cow-upper/$pd/sidecar_kvdie_row6_1201.json" "$d/view/$pd/sidecar_kvdie_row6_1201.json" --chdir "$d/view" \
 env OT_PLAN_GATE_PRE=off python3 -IB tools/die_plan/bind.py bind "$plan" --out "$d/bind" --asbuilt "$pd/asbuilt_C3_ROW6.json" --mem 84 --strict --all-gaps > "$d/bind.log" 2>&1

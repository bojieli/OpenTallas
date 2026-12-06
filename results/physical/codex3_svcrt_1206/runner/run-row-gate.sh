#!/bin/bash
set -euo pipefail
source ./require-fleet.sh
w=$(pwd)
pool=$(dirname "$(dirname "$w")")
src="$pool/SVC-ARCH/row3/tree_mat"
rt="$pool/rt/193e964c8e2d"
out="$w/row-gate"
mkdir "$out"
cp -al "$src" "$out/tree"
chmod u+w "$out/tree/physical/die_plan/s81" "$out/tree/rtl/dsrom_sys/s81_dv/svc_rs"
export OT_ROW_GATE_LIGHT=0 OT_PRE_BASE_CACHE="$w/row-pre-cache"
exec python3 -I "$rt/tools/die_plan/row_gate.py" gate --local --keep-tree --no-r8 \
    --die s81 --src "$src" --base physical/die_plan/s81/plan_row_SVC-ARCH.json \
    --asbuilt physical/die_plan/s81/plan_of_record/native_bind/asbuilt_formg2e_crs4_lgate_1201.json \
    --row "script:$w/replay-corrected-row.py::{in} {out} {report} $w" --out "$out" \
    --types svc_hi_dsdv_svc_rs__t4 --rt "$rt" --lane CODEX3-SVCRT --row-id SVC-ROW3-ARRIVAL-REPLAY \
    --env "OT_BIND_YOSYS=$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys" --mem 96 --bind-mem 48

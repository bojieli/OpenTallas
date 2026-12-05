#!/bin/bash
set -eu
D=/srv/opentallas-scratch2/claude
W=$PWD
root=$W/root
cp -a "$D/KV-PERIOD/work/root" "$root"
test ! -L "$root/tools/qwen_kv_die"
test ! -L "$root/tools/qwen_kv_die/kv_static_programme.py"
python3 "$D/KV-BOOT-R5F/patch.py" "$root/tools/qwen_kv_die/kv_static_programme.py"
bind=$D/KV-PUB-R5/combF/gateF/bind
export PYTHONDONTWRITEBYTECODE=1 OT_KV_MU_FRAME_F=5 OT_KV_MU_LINK_WINDOWS=1 OT_KV_HEAD_PREP_EDGES=21 OT_KV_CAL_OFS=-8 OT_KV_COMPUTE_RECORD_TXD=18 CST=7,7,7,8,8,8
export OT_KV_PLAN_JSON=$D/kv-int-r4/c2/gate_lockup_1130/kv_r5f_pub_1203/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-PUB-R5-F.json
export OT_KV_CORE_SPLITS=$D/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json
pids=()
for pair in '0 0' '4 0' '0 3' '4 3'; do
  read -r b f <<< "$pair"
  group="$W/B${b}F${f}"
  python3 "$W/price_inputs.py" "$bind/bus_groups.json" "$group" --broadcast "$b" --ft6 "$f"
  for file in bind_core_input_pipe.json param_regen.json; do ln -s "$bind/$file" "$group/$file"; done
  (cd "$root"; rc=0; bash physical/die_plan/qwen_kvsys/boot_v36/run_mu833.sh "$group" "$group/image" > "$group/compile.log" 2>&1 || rc=$?; echo "$rc" > "$group/rc"; exit "$rc") &
  pids+=("$!")
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
exit "$rc"

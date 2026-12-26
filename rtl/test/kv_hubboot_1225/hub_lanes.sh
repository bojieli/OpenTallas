#!/bin/bash
# all boot-loaded lane numbers of hub_C together: hub_lanes.sh OUT   (OT_REUSE=1: keep the built simulator)
unset MAKEFLAGS
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); mkdir -p "$o/obj"; n=$r/rtl/hdc/nearhbm; h=$r/rtl/qwen_sys/kv_hubboot_20261225
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
[ "${OT_REUSE:-0}" = 1 ] && [ -x "$o/obj/sim" ] || "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -j "${OT_JOBS:-16}" -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0" --top-module tb_hub_lanes -I"$h" --Mdir "$o/obj" -o sim "$r/rtl/test/kv_hubboot_1225/tb_hub_lanes.sv" "$h"/qkd_kv_{hub_boot_ext,lane_ring}.sv \
 "$n"/ot_qwen_tp8_pv_wide_{ctl_tbfl,pair}.sv "$n"/ot_qwen_tp8_pv{16_slice_gen,_slice_lc_gen}.sv "$n/ot_qwen_nearhbm_prod.sv" "$r"/rtl/hdc/ot_hdc_{fp32_add_lat,prefix,fastfp}.sv "$r/rtl/lib/ot_rst_relay_bounded32.sv" \
 "$r/rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv" "$r/physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v" > "$o/b.log" 2>&1 || { grep -m5 '%Error' "$o/b.log"; echo "HUB_LANES BUILD FAIL"; exit 1; }
one(){ w=$1; shift; l=$("$o/obj/sim" "$@" 2>&1 | grep '^HUB_LANES' | tail -1); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && echo "ok want=$w $* | $l" || echo "WRONG want=$w $* | $l"; }
export -f one; export o
{ for s in $(seq 1 24); do echo "PASS +seed=$s +late=$([ $((s % 2)) = 0 ] && echo 00 || printf %02x $((s * 37 % 255 + 1)))"; done
  for s in 31 32 33 34; do echo "PASS +seed=$s +late=00 +longe"; done; echo "FAIL +seed=31 +late=00 +longe +f=21 +d=1"; echo "FAIL +seed=31 +late=00 +longe +f=36 +d=-1"   # E launch above 255
  for s in 1 2 5; do echo "FAIL +seed=$s +late=00 +dr=3"; echo "FAIL +seed=$s +late=00 +dr=3 +cf=4"; done     # header 3 later than the plan (the old return pads); cf=4: FIRST_INPUT_AGE moved along, V words not
  echo "FAIL +seed=3 +late=11 +f=6 +d=-1"; echo "FAIL +seed=3 +late=11 +f=7 +d=-1"            # JOIN_GO 2 with late banks
  echo "FAIL +seed=5 +late=00 +ord=3"; echo "FAIL +seed=5 +late=00 +ord=60"         # words out of order (3: with fields, 60: reserve)
  for m in 0 5 26; do echo "FAIL +seed=5 +late=00 +miss=$m"; done             # one boot word sent to another target
  for f in $(seq 0 7) $(seq 13 52); do for d in 1 -1; do echo "FAIL +seed=5 +late=00 +f=$f +d=$d"; done; done; } | xargs -P 12 -L 1 bash -c 'one "$@"' _ > "$o.txt"
t=$(wc -l < "$o.txt"); g=$(grep -c '^ok' "$o.txt"); grep '^WRONG' "$o.txt" | head -20
p=$(grep '^ok want=PASS' "$o.txt" | grep -vc 'skew=0..0 '); [ "$p" = 0 ] || { echo "$p passing runs with a skew"; exit 1; }; grep 'dr=3' "$o.txt"
[ "$t" = 139 ] && [ "$g" = "$t" ] && echo "HUB_LANES ALL PASS $g/$t" || { echo "HUB_LANES ALL FAIL $g/$t"; exit 1; }

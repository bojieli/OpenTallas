#!/bin/bash
# the derived KV die netlist (bind/kv45/kv_hubboot_netlist.py) around the boot-loaded lane values: hubboot_netlist.sh OUT CORE_RTL
# CORE_RTL: RTL of the routed wide qkd_kvs_ctl (db 38d497c78203)
export CCACHE_DISABLE=1
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); C=$(realpath "$2"); T=$r/rtl/test/kv_hubboot_1225; X=$r/rtl/qwen_sys/kv_hubboot_20261225; mkdir -p "$o"
V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; [ -x "$V" ] || V=verilator
N=$r/physical/die_plan/qwen_kvsys/bind/kv45/die_bound_native_mission_lc_kst2_hb_sp11.v.gz
Y=$(for d in $(cd "$r" && git ls-files rtl | grep '\.s\?v$' | grep -v /test/ | xargs -n1 dirname | sort -u); do echo "-y $r/$d"; done)
one(){ m=$1; d=$o/$m; mkdir -p "$d"; python3 -I "$T/hubboot_sub.py" "$N" "$d/sub.sv" $([ "$m" = good ] || echo "$m") > "$d/cut.log" 2>&1 || { echo "WRONG cut $m"; return; }
 # nets whose driver lies outside the cut: 0, so that the random power-up runs randomise registers only (they were 0 before, too)
 "$V" --lint-only --timing -Wno-fatal -Wno-lint -Wno-style -Wwarn-UNDRIVEN -DDRL=24 --top-module tb_hubboot_sub -I"$X" "$X"/*.sv "$C"/*.sv "$C"/*.v $EXTRA $Y "$d/sub.sv" "$T/tb_hubboot_sub.sv" > "$d/und.log" 2>&1
 python3 -I "$T/hubboot_tie.py" "$d/und.log" "$d/sub.sv" >> "$d/cut.log" || { echo "WRONG tie $m"; return; }
 "$V" --x-initial unique --x-assign unique --binary --timing -Wno-fatal -Wno-style -Wwarn-WIDTH -Wwarn-PINMISSING -DDRL=24 -j 4 -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0" --top-module tb_hubboot_sub -I"$X" --Mdir "$d/obj" -o sim "$d/sub.sv" "$T/tb_hubboot_sub.sv" \
  "$X"/*.sv "$C"/*.sv "$C"/*.v $EXTRA $Y > "$d/b.log" 2>&1 || { echo "WRONG build $m: $(grep -m1 %Error "$d/b.log")"; return; }
 # width or missing-pin warnings inside the cut netlist itself
 echo "$m: $(grep -E '%Warning-(WIDTH\w*|PINMISSING|PINCONNECTEMPTY)' "$d/b.log" | grep -c '/sub.sv') width / pin warnings in the netlist lines"; }
H=$r/rtl/hdc/nearhbm; EXTRA="$r/rtl/qwen_sys/kv_rly_std_20261016/qkd_rlys.sv $r/rtl/hdc/ot_hdc_sfu.sv $H/ot_nhb_tiles.sv $H/ot_qkd_ahub_core.sv $H/ot_qwen_nearhbm_sfu_p.sv $H/qkd_ahub_static_dw.sv $H/ot_qwen_nearhbm_attn_hub_p.sv $r/rtl/hdc/ot_hdc_fp32_add_lat_nr.sv $r/rtl/qwen_sys/split_20261014/qkd_native_attention_record.sv $r/rtl/qwen_sys/kv_bootage_20261019/qkd_kvs_attn_r17.sv"
ls "$o"/*/obj/sim >/dev/null 2>&1 && { echo "HUBBOOT_NETLIST FAIL $o holds an older build, give a new folder"; exit 1; }
for m in good swap field xtap flush; do one $m & done; wait
t=0; g=0
run(){ w=$1; m=$2; shift 2; l=$("$o/$m/obj/sim" "$@" 2>&1 | grep '^HUBBOOT_SUB'); t=$((t+1)); [ "$(echo "$l" | cut -d' ' -f2)" = "$w" ] && { g=$((g+1)); echo "ok want=$w $m $* | $l"; } || echo "WRONG want=$w $m $* | $l"; }
run PASS good +p0=360 +p1=104 +dr=340; run PASS good +p0=104 +p1=360 +dr=84; run PASS good +p0=511 +p1=1 +dr=256; run PASS good +p0=360 +p1=104 +f0=104; run PASS good +p0=360 +p1=104 +jo=2
for z in 1 2 3 4 5 6; do run PASS good +p0=360 +p1=104 +dr=340 +verilator+rand+reset+2 +verilator+seed+$z; done   # random power-up values
run FAIL swap +p0=360 +p1=104 +dr=340; run PASS swap +p0=360 +p1=257 +dr=339; run FAIL field; run FAIL xtap; run FAIL flush
[ $g = $t ] && echo "HUBBOOT_NETLIST ALL PASS $g/$t" || { echo "HUBBOOT_NETLIST FAIL $g/$t"; exit 1; }

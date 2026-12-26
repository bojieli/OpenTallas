#!/usr/bin/env bash
# usage: OUT
# KV-CAL15 10-20: the die-composed embedding calendar (kv_static_programme cal_deltas + kvjc3_pc_chain.emb_calendar with
# per-stack down / return relays) played on the real root -> 4 x 32 stations -> es merges -> return trains -> join4_cal
# RTL with the route-A die relay lines, the fan-root/join start skew and join4_cal PIPE_JOIN (tb_kvcal15_emb_die.sv).
# Positives (every join word at the compiled edge, exact data, no fault):
#   p_die   GEN9 i13a relays + HROOT_LAND (+1 chain / +1 return) + skew 1 + PIPE_JOIN 1  (the admitted die point)
#   p_land  HROOT_LAND alone (down 1 / return 1 on every stack, skew 0, PJ 0)             (Codex 740bde993 law)
#   p_base  GEN9 i13a relays, unlanded, PJ 0
# Mutants on p_die (must FAIL): m1 no skew, m2 return relays not compiled (LAND return missed), m3 PIPE_JOIN edge not
# priced, m4 es_cfg at relays 0 (today's production image on this die).
# KV-EMBWIN16 10-20: EW (default 595) adds the row header deadline (kvcal15_emb_die_model --window) to p_die: the last join
# word + 1 must reach row_tx by the header slot of the grown window; m5 = the same die point at window EW - 1, m6 = at the
# priced window 272 (today's calendar) must FAIL on the deadline.
# 12-25: c_die = the bound chain station (two registers per PC) + registers between the PCs (kv_pc_chain_example.json) must
# PASS; c5 (today's calendar: neither known), c6 (none between), c7 / c8 (one outward / return register missed) must FAIL.
# r_die / r5 = c_die / c5 at the production controller latency.  c5z: today's calendar with no registers between the PCs must FAIL too.
set -euo pipefail
cd "$(dirname "$0")/../..";out=${1:?out};mkdir -p "$out";out=$(cd "$out"&&pwd);export TMPDIR="$out"
v=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
"$v" --version > "$out/verilator.txt"
E=rtl/qwen_sys/static_embedding_20261014;S=rtl/qwen_sys/static_kv_20261014;T=rtl/test/qwen_static_kv
src=(rtl/lib/ot_rst_relay.sv $S/qkd_kv_es_fan_root.sv $E/qkd_kv_pc_chain_station.sv $E/qkd_embedding_static_map.sv
     $E/qkd_static_kv_pc_es_merge.sv $E/qkd_embedding_static_return_head.sv $E/qkd_embedding_static_return_hop.sv
     $E/qkd_embedding_static_join.sv $E/qkd_embedding_static_join_fan32.sv $E/qkd_embedding_static_join4.sv $E/qkd_embedding_static_join4_cal.sv $T/tb_kvcal15_emb_die.sv)
DIE_DN=83,25,72,16; DIE_RT=67,21,77,32          # WS WN ES EN: i13a relay_stages + HROOT_LAND (see README)
EW=${EW:-595}
B=results/kv_host_regen_1/rtl_rf5/qkd_kvs_pcc
srcb=("${src[@]/$E\/qkd_kv_pc_chain_station.sv/$B/qkd_kv_pc_chain_station_b.sv}" $B/ot_kvpc_pin_ff.sv)
for f in qkd_static_kv_pc_es_merge qkd_embedding_static_return_hop qkd_embedding_static_map; do srcb=("${srcb[@]/$E\/$f.sv/$B/$f.sv}"); done
# the bound cores need the production calendar (kv_static_programme OT_KV_PCC_RF4: latency 535, the scale read 8 edges behind the code
# read); the bench controller answers after 429 edges, the longest wait measured (kv_window/run_kv_pair.sh)
RF4="--ctrl-lat 535 --scale-gap 8"
runc(){ # name mut table [controller wait]: p_die relays on the bound chain
 local n=$1 md="$out/$1"
 python3 tools/qwen_kv_die/kvcal15_emb_die_model.py --down $DIE_DN --ret $DIE_RT --skew 1 --pj 1 --mut $2 --chain "$3" $RF4 --out "$md" > "$md.model.log" 2>&1
 "$v" --binary --timing -O1 -Wno-fatal --top-module tb_kvcal15_emb_die -DOT_KC15_ER=${4:-429} -I"$md" -DOT_KC15_DIR=\"$md\" \
   --Mdir "$md/obj" "${srcb[@]}" > "$md/build.log" 2>&1 || { echo "FAIL build $n" > "$out/$n.log"; return; }
 "$md/obj/Vtb_kvcal15_emb_die" > "$out/$n.log" 2>&1 || true
 rm -rf "$md/obj"; }
X=tools/qwen_kv_die/kv_pc_chain_example.json
python3 - "$X" "$out/zero.json" <<'P'
import json, sys
d = json.load(open(sys.argv[1]))
for s in d['stacks'].values():
    for t in s.values():
        for k in t: t[k] = 0
json.dump(d, open(sys.argv[2], 'w'))
P
runc c_die 0 $X & runc c_zero 0 "$out/zero.json" & runc c5z 5 "$out/zero.json" &
for m in 5 6 7 8; do runc c$m $m $X & done
runc e_die 0 $X 527 & runc e_late 0 $X 528 &       # the last edge both words of a pair may arrive on, and one later
run(){ # name mut down ret skew pj [window]
 local n=$1 m=$2 d=$3 r=$4 k=$5 p=$6 w=${7:-} md="$out/$1"
 python3 tools/qwen_kv_die/kvcal15_emb_die_model.py --down $d --ret $r --skew $k --pj $p --mut $m --out "$md" ${w:+--window $w} > "$md.model.log" 2>&1
 "$v" --binary --timing -O1 -Wno-fatal --top-module tb_kvcal15_emb_die -I"$md" -DOT_KC15_DIR=\"$md\" \
   --Mdir "$md/obj" "${src[@]}" > "$md/build.log" 2>&1 || { echo "FAIL build $n" > "$out/$n.log"; return; }
 "$md/obj/Vtb_kvcal15_emb_die" > "$out/$n.log" 2>&1 || true
 rm -rf "$md/obj"; }
run p_die 0 $DIE_DN $DIE_RT 1 1 $EW &
run m5 0 $DIE_DN $DIE_RT 1 1 $((EW - 1)) &
run m6 0 $DIE_DN $DIE_RT 1 1 272 &
run p_land 0 1,1,1,1 1,1,1,1 0 0 &
run p_base 0 82,24,71,15 66,20,76,31 1 0 &
for m in 1 2 3 4; do run m$m $m $DIE_DN $DIE_RT 1 1 & done
wait
ok=1
for n in p_die p_land p_base c_die c_zero e_die; do echo "== $n: $(grep -E '^(PASS|FAIL)' "$out/$n.log" | tail -1)"; grep -q '^PASS' "$out/$n.log" && ! grep -q '^FAIL' "$out/$n.log" || ok=0; done
for n in m1 m2 m3 m4 c5 c6 c7 c8 c5z e_late; do echo "== $n: $(grep -E '^FAIL' "$out/$n.log" | tail -1)"; grep -q '^FAIL MUT' "$out/$n.log" || ok=0; done   # a build failure is not a witness
grep -q '^PASS KVEMBWIN16_HEADER' "$out/p_die.log" || ok=0
for n in m5 m6; do echo "== $n: $(grep -E '^FAIL header' "$out/$n.log" | head -1)"; grep -q '^FAIL header' "$out/$n.log" && grep -q '^FAIL MUT' "$out/$n.log" || ok=0; done
[[ $ok == 1 ]] || { echo FAIL KVCAL15_EMB_DIE; exit 1; }
echo "PASS KVCAL15_EMB_DIE_LAND_PJ_SKEW_DIE_RELAYS_EXACT_MUTANTS_FAIL + KVEMBWIN16 header deadline window $EW (m5 $((EW - 1)) / m6 272 FAIL) + bound chain"

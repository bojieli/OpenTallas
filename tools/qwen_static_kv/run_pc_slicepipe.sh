#!/usr/bin/env bash
# OT_KV_PC_SLICEPIPE: host slice of a kv3_pc cluster with registers across its distance.  Whole slice against the same file with the switch
# off, its static port cycle by cycle, and red controls (one register rank missing, a lost entry, a wrong ledger bit).  Ends with PASS or FAIL.
#   tools/qwen_static_kv/run_pc_slicepipe.sh        (iverilog, about 2 minutes, one thread)
set -u
cd "$(dirname "$0")/../.." || exit 2
W=$(mktemp -d); trap 'rm -r "$W"' EXIT
S=rtl/qwen_sys/split_20261014/qkd_host_pc_slice.sv
L=(); M=(qkd_host_static_pc_emback qkd_hbm_boot_pc qkd_hbm_boot_static qkd_hbm_boot_static_completion qkd_static_completion_ownerdemux qkd_host_ingest_station)
for m in "${M[@]}"; do f=$(grep -lE "^module $m\b" rtl/qwen_sys/*/$m.sv 2>/dev/null | head -1); [ -n "$f" ] || { echo "FAIL no source of $m"; exit 1; }; L+=("$f"); done
# the reference: same sources, switches off, modules renamed; compiled last because `undef holds to the end of the run
R="\\b($(IFS='|'; echo "${M[*]}")|qkd_host_pc_slice)\\b"
{ echo '`undef OT_KV_PC_SLICEPIPE'; echo '`undef OT_KV_PC_HOP'; echo '`undef OT_KV_PC_RSELREP'; cat "$S" "${L[@]}" | sed -E "s/$R/\\1_ref/g"; } > "$W/ref.sv"
SW="-DOT_KV_PC_SLICEPIPE -DOT_KV_PC_HOP -DOT_KV_PC_RSELREP"
bad=0
slice() { iverilog -g2012 -s tb_qkd_host_pc_slicepipe $2 $3 -o "$W/s" rtl/test/qwen_kv_die/tb_qkd_host_pc_slicepipe.sv "${1:-$S}" "${L[@]}" "$W/ref.sv" && vvp -n "$W/s" | grep "^BENCH\|^PASS NEW=1\|^FAIL NEW=1"; }
port() { iverilog -g2012 -s tb_qkd_host_static_pc_emback_p -DOT_KV_PC_SLICEPIPE $1 -o "$W/p" rtl/test/qwen_kv_die/tb_qkd_host_static_pc_emback_p.sv "$S" "${L[@]}" && vvp -n "$W/p" | grep -E "^ *(PASS|FAIL|FAULT_[A-Z]+) " | tail -1; }
want() { echo "$1: $3"; grep -q "$2" <<< "$3" || { bad=$((bad+1)); echo "  ^^ NOT AS EXPECTED ($2)"; }; }
P=-Ptb_qkd_host_pc_slicepipe; Q=-Ptb_qkd_host_static_pc_emback_p
for s in 1 2 3; do want "switch on, seed $s" "BENCH PASS" "$(slice "" "$SW" "$P.SEED=$s" | tail -1)"; done
want "switch on without HOP and RSELREP" "BENCH PASS" "$(slice "" -DOT_KV_PC_SLICEPIPE "$P.SEED=4" | tail -1)"
want "switch on, late memory" "BENCH PASS" "$(slice "" "$SW" "$P.LAT=40" | tail -1)"
for s in 1 2; do want "switch off, cycle for cycle the original, seed $s" "BENCH PASS" "$(slice "" "" "$P.SEED=$s $P.SAME=1" | tail -1)"; done
want "control: SAME=1 sees the switch" "BENCH FAIL" "$(slice "" "$SW" "$P.SAME=1" | tail -1)"
want "corrupt boot read: boot_ok stays 0" "BENCH PASS" "$(slice "" "$SW" "$P.FM=1" | tail -1)"
want "controller fault after release: boot_fault" "BENCH PASS" "$(slice "" "$SW" "$P.FM=2" | tail -1)"
want "missing completion: boot_ok stays 0" "BENCH PASS" "$(slice "" "$SW" "$P.FM=3" | tail -1)"
for s in 1 2 3 4; do want "static port, command +2 and acknowledge +3 cycles, seed $s" "^PASS" "$(port "$Q.SEED=$s")"; done
for s in 1 2 3; do want "static port, wrong completion, seed $s" "FAULT_BOTH" "$(port "$Q.BP=1 $Q.N=4000 $Q.SEED=$s")"; done
want "control: wrong ledger bit" "^FAIL" "$(port "$Q.MUT=1")"
want "control: wrong copy" "^FAIL" "$(port "$Q.MUT=2")"
mut() { sed "$2" "$S" > "$W/m.sv"; cmp -s "$W/m.sv" "$S" && { bad=$((bad+1)); echo "NOT INJECTED $1"; return; }; want "control: $1" "BENCH FAIL" "$(slice "$W/m.sv" "$SW" "$P.FM=$3" | tail -1)"; }
mut "one data rank missing" 's/a2<=a1;/a2<=a0;/' 0
mut "group select missing" 's/gs<=sel1;/gs<=0;/' 0
mut "one valid rank missing" 's/e_v<=d_v;/e_v<=c_v;/' 0
mut "ledger entry 9 lost" 's/sv<=push_v;if(sv)wp/sv<=push_v;if(sv\&\&wp!=9)wp/' 0
mut "boot compare blind" 's/m0<=|n0;/m0<=0;/;s/m1<=|n1;/m1<=0;/' 1
[ $bad = 0 ] && echo PASS || { echo "FAIL $bad"; exit 1; }

#!/bin/bash
# LEP-RX-ADVCOPY check.   Usage: head_lep_rx_advcopy_bench.sh KIT_RTL_DIR WORK_DIR   (KIT_RTL_DIR = rtl/ of a generated hd_lep0N kit)
# 1. simulation: the endpoint before and after the option in lockstep, every output equal in every cycle; two mutants must FAIL.
# 2. induction (yosys): every per-bank copy equals the shared flag / write enable it replaces; the same two mutants must not prove.
# Exit 0 only when every verdict is the expected one.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd); R=$(cd "$1" && pwd); mkdir -p "$2"; cd "$2" || exit 1
export PATH=$HOME/.local/opentallas-tools/bin:$PATH
C=$R/ot_s81hd_lep0N_split_tx_io_stages.sv; N=$R/ot_s81hd_lep_nr.sv; T=$HERE/head_lep_rx_advcopy.py; bad=0
python3 -I "$T" "$C" "$N" off.sv --rx-advcopy 0 && cmp "$C" off.sv && echo "OFF byte-identical" || bad=1
python3 -I "$T" "$C" "$N" on.sv || exit 1
sed 's/\.d_p(peer_next_nz)/.d_p(next_nz)/' on.sv > swap.sv; cmp -s on.sv swap.sv && { echo "mutant swap not built"; exit 1; }
python3 -I - "$C" old.sv <<'P' || exit 1
import re, sys
s = open(sys.argv[1]).read()
for m in set(re.findall(r"^\s*(?:\(\*.*?\*\)\s*)?module\s+(\w+)", s, re.M)):
    s = re.sub(r"\b%s\b" % m, m + "_o", s)
open(sys.argv[2], "w").write(s)
P
L=$(ls "$R"/*.sv | grep -vE 'lep0N|lep_pair')
D="-DSYNTHESIS -DOT_COLL_NATIVE32 -DOT_COLL_NATIVE32_OFF -DOT_HEAD_LEP_EAST_RX_NZ_PREDICT"
sim() {  # name expect source defines...
  local n=$1 exp=$2 f=$3 got=FAIL; shift 3; rm -rf "c_$n"
  verilator --binary --timing -j 4 --build-jobs 8 -Wno-fatal -Wno-lint -Wno-style --top-module tb --Mdir "c_$n" $D "$@" $L old.sv "$f" \
    "$HERE/testdata/perr_st/sram_sim.v" "$ROOT/rtl/dsrom_sys/s81_head/test/tb_head_lep_rx_advcopy.sv" > "c_$n.build" 2>&1 \
    || { echo "SIM $n BUILD_FAIL"; grep -m5 "%Error" "c_$n.build"; bad=1; return; }
  timeout 2400 "c_$n/Vtb" > "c_$n.run" 2>&1; grep -q "^LEP_RX_ADVCOPY PASS" "c_$n.run" && got=PASS
  grep -q "^LEP_RX_ADVCOPY" "c_$n.run" || got=NO_VERDICT
  [ $got = "$exp" ] || bad=1; echo "SIM $n expect=$exp got=$got $(grep ^cycles "c_$n.run")"
}
prove() {  # name expect source defines...   Asserts: copy == shared flag, copy == partner flag, copy == vq && n != DR, per lane and bank
  local n=$1 exp=$2 f=$3 got=OPEN; shift 3
  cat > "p_$n.ys" <<Y
read_verilog -sv -formal $D -DOT_LEP_RX_ADVCOPY_FORMAL $* $(echo $L) $f
read_verilog -lib $(ls "$R"/*_bb.v | tr '\n' ' ')
hierarchy -check -top ot_s81hd_lep_idx_nr_txext -chparam DT 512 -chparam DR 28 -chparam CRED 28 -chparam SRAM 1 -chparam NB 80 -chparam RX_SRAM 1 -chparam IN_PIPE 1 -chparam NATIVE32 1 -chparam IDX_EN 0 -chparam TXI 8738 -chparam RXH 1
proc
setattr -mod -unset keep_hierarchy
setattr -unset keep
flatten
async2sync
chformal -lower
select -assert-count 60 t:\$assert
delete o:*
opt_clean -purge
memory_map
opt -fast
sat -tempinduct-inductonly -prove-asserts -set-assumes -maxsteps 3 -timeout 1200 -verify
Y
  yosys -q -l "p_$n.log" "p_$n.ys" > "p_$n.out" 2>&1 && grep -q "Induction step proven: SUCCESS" "p_$n.log" && got=PROVED
  grep -q "Trying induction" "p_$n.log" || got=NOT_RUN     # a parse or shape error is no verdict
  [ $got = "$exp" ] || bad=1; echo "PROVE $n expect=$exp got=$got"
}
sim on PASS on.sv; sim mut_nofull FAIL on.sv -DOT_S81HD_LEP_MUT_ADVNF; sim mut_swap FAIL swap.sv
prove on PROVED on.sv; prove mut_nofull OPEN on.sv -DOT_S81HD_LEP_MUT_ADVNF; prove mut_swap OPEN swap.sv
[ $bad = 0 ] && echo "LEP_RX_ADVCOPY_BENCH PASS" || echo "LEP_RX_ADVCOPY_BENCH FAIL"; exit $bad

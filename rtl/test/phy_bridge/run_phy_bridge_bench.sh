#!/bin/bash
# PHY-BRIDGE gate: the generated register bridge under real K-face traffic, against the direct connection.
#   run_phy_bridge_bench.sh ROWS.json BRIDGE OUT [THREADS]        (run from the repo root; verilator >= 5 on PATH)
# ROWS.json = tools/die_plan/phy_bridge.py rows output; BRIDGE = a bridge partition of it (e.g. phy_br_8_12).
# Good build: every run PASS.  Controls that must FAIL, one planted fault each: the six bridge mutants of
# `phy_bridge.py bench` (drop, swap, stuck, hold, epoch, cross), the controller mutant S81CTRL_MUT_CREDIT, and a reset
# shorter than the lane (+RSTLEN=1).  Also proves the module elaborates in the bind's frontend when yosys with the
# read_slang command is at hand (OT_BIND_YOSYS or yosys): read_slang of the generated module + cells, hierarchy -check.
set -u
R=${1:?rows.json}; B=${2:?bridge}; O=${3:?out dir}; T=${4:-4}
C=rtl/dsrom_sys/s81_ph/ctrl; L=rtl/dsrom_sys/s81_link; TB=rtl/test/phy_bridge/tb_phy_bridge.sv
mkdir -p "$O"
python3 tools/die_plan/phy_bridge.py check "$R" > "$O/contract.log" 2>&1 || { echo "CONTRACT FAIL"; cat "$O/contract.log"; exit 1; }
python3 tools/die_plan/phy_bridge.py bench "$R" "$B" --out "$O/gen" > "$O/gen.log" 2>&1 || { echo "GEN FAIL"; cat "$O/gen.log"; exit 2; }
MOD=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['module'])" "$O/gen/bench.json")
MUTS=$(python3 -c "import json,sys;print(' '.join(json.load(open(sys.argv[1]))['mutants']))" "$O/gen/bench.json")
RMIN=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['reset_min_cycles'])" "$O/gen/bench.json")
b(){ # b <name> <module dir> <defines>
  verilator --binary --timing -j "$T" --top-module tb_phy_bridge -Wno-fatal -Wno-WIDTH -Wno-UNOPTFLAT -Wno-LATCH \
    -Wno-CASEINCOMPLETE -Wno-BLKSEQ -Wno-MULTIDRIVEN $3 -Mdir "$O/$1" -I"$O/gen" -y $C -y $L -y rtl/dsrom_sys/s81_ph \
    $L/ot_s81_hbm_pcc.sv $C/ot_s81ph_afifo_g.sv rtl/dsrom_sys/s81_ph/ot_s81ph_afifo.sv $C/ot_s81ph_ctrl_pcr.sv \
    "$O/gen/good/ot_dp_cells.sv" "$2/$MOD.sv" "$O/gen/phy_bridge_flat.sv" $TB > "$O/build_$1.log" 2>&1 \
    || { echo "BUILD FAIL $1"; tail -5 "$O/build_$1.log"; exit 2; }; }
rc=0
: > "$O/good.out"; : > "$O/controls.out"
b good "$O/gen/good" ""
for a in "+SEED=1" "+SEED=2 +RATE=30" "+SEED=3 +RATE=5 +WP=60" "+SEED=4 +MAXL=1 +WP=0" "+SEED=5 +CKH=900" "+SEED=6 +RATE=50 +CKH=900 +RSTLEN=$((RMIN + 8))" "+SEED=7 +NORST=1"; do
  "$O/good/Vtb_phy_bridge" $a | grep -E "^RESULT|^WIRE|^EPOCH|^SEQ|^CMP" | tee -a "$O/good.out" | grep -q ' PASS$' || { echo "FAIL good $a"; rc=1; }
done
for m in $MUTS; do
  b "mut_$m" "$O/gen/mut_$m" ""
  "$O/mut_$m/Vtb_phy_bridge" +SEED=1 | grep RESULT | sed "s/^/CONTROL $m: /" | tee -a "$O/controls.out" | grep -q ' FAIL$' || { echo "CONTROL NOT CAUGHT $m"; rc=1; }
done
b mut_credit "$O/gen/good" "+define+S81CTRL_MUT_CREDIT"
"$O/mut_credit/Vtb_phy_bridge" +SEED=1 | grep RESULT | sed "s/^/CONTROL credit: /" | tee -a "$O/controls.out" | grep -q ' FAIL$' || { echo "CONTROL NOT CAUGHT credit"; rc=1; }
"$O/good/Vtb_phy_bridge" +SEED=1 +RSTLEN=1 | grep RESULT | sed "s/^/CONTROL short_reset: /" | tee -a "$O/controls.out" | grep -q ' FAIL$' || { echo "CONTROL NOT CAUGHT short_reset"; rc=1; }
# the bind's own frontend (tools/die_plan/bind_elab.py yosys_script: read_slang --keep-hierarchy ...), here WITHOUT
# --allow-use-before-declare, so a name used before its declaration is an error and not a tolerated habit
Y=${OT_BIND_YOSYS:-yosys}; M=""
"$Y" -p "help read_slang" >/dev/null 2>&1 || M="-m slang"
if "$Y" $M -p "help read_slang" >/dev/null 2>&1; then
  "$Y" $M -q -l "$O/slang.log" -p "read_slang --keep-hierarchy --top $MOD $O/gen/good/ot_dp_cells.sv $O/gen/good/$MOD.sv; hierarchy -check -top $MOD; stat" > "$O/slang.out" 2>&1 \
    && echo "SLANG-ELAB $MOD ot_dp_st $(grep -c 'u_ft_.*_s[0-9]' "$O/gen/good/$MOD.sv") stations PASS" | tee -a "$O/good.out" \
    || { echo "SLANG-ELAB FAIL"; tail -5 "$O/slang.out"; rc=1; }
else
  echo "SLANG-ELAB NOT RUN (no yosys with read_slang; set OT_BIND_YOSYS)" | tee -a "$O/good.out"
fi
[ $rc = 0 ] && echo "PHY_BRIDGE_BENCH PASS $(grep -c ' PASS$' "$O/good.out") good, $(grep -c ' FAIL$' "$O/controls.out") controls caught" \
            || echo "PHY_BRIDGE_BENCH FAIL"
exit $rc

#!/bin/bash
# QC-PIPE-RTL 12-25: bench.sh OUT [DEFINES]   falling-edge relay ot_dp_negrl: posedge launch -> relay -> posedge capture equals the direct path (+0 cycles).
# Controls (must FAIL): '+define+CTRL_POS' (rising-edge relay, +1 cycle), '+define+CTRL_TWO' (two falling-edge relays, +1 cycle).
set -u; O=$1; mkdir -p "$O"; cd "$(git rev-parse --show-toplevel)"
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
"$V" --binary --timing -O1 -j 4 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --x-assign 0 --x-initial 0 ${2:-} --top-module tb_negrl \
  rtl/common/ot_dp_negrl.sv rtl/test/common/negrl/tb_negrl.sv -Mdir "$O/obj" > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
"$O/obj/Vtb_negrl" | tee "$O/run.log" | grep NEGRL; grep -q 'NEGRL.*PASS' "$O/run.log"

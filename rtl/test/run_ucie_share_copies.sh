#!/usr/bin/env bash
# Select copies of qfd_ucie_static_share (OT_UCIE_TIMING): the shell registers + share are proven equal to the build without the define, reset free at every
# cycle (data and valids in the same cycle, fault one cycle later).  Red controls: one copy on another bit, one copy inverted.  $1 = work dir, YOSYS = tool
set -eu
R=$(cd "$(dirname "$0")/../.." && pwd); W=${1:-$(mktemp -d)}; mkdir -p "$W"; W=$(cd "$W" && pwd); Y=${YOSYS:-yosys}; S=$R/rtl/physical/ot_qfd_ucie_static_share.sv
for n in old new; do sed "s/module qfd_ucie_static_share/module share_$n/" "$S" > "$W/share_$n.sv"; done
run() {  # name bad-copy kind output expected-rc
  sed "s/BADK=-1, BADS=0/BADK=$2, BADS=$3/" "$R/rtl/test/ucie_share_copies_pair.sv" > "$W/$1.sv"; rc=0
  (cd "$W" && "$Y" -q -p "read_verilog -sv share_old.sv; read_verilog -sv -DOT_UCIE_TIMING share_new.sv; read_verilog -sv $1.sv; prep -flatten -top pair; async2sync; dffunmap; opt_clean; sat -tempinduct -set-init-zero -maxsteps 12 -prove $4 1 -verify pair" > "$1.log" 2>&1) || rc=1
  [ $rc = 0 ] || grep -q "proof did fail" "$W/$1.log" || { echo "FAIL $1: tool error"; exit 1; }
  [ $rc = "$5" ] || { echo "FAIL $1"; exit 1; }; echo "ok $1"
}
run data -1 0 ok 0; run fault -1 0 okf 0; run wrong_bit 7 0 ok 1; run inverted 18 1 ok 1; run wrong_bit_fault 7 0 okf 1
echo UCIE_SHARE_COPIES_PASS

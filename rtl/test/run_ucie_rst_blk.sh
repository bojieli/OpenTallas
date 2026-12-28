#!/bin/bash
# run_ucie_rst_blk.sh OUT [OLD.sv]     UCIe gearbox: FDI-side resets released by the block clock (define OT_UCIE_RST_BLK, 2026-12-26)
#  1 without the define the source is token for token OLD.sv (if given), apart from the added output phy_rst_n = rst_n
#  2 lockstep old form / new form: 30 release points, reset in traffic, all outputs at every tick; 3 a release after rb_n (MUT 7) must be found
set -eu
OUT=$(mkdir -p "$1" && readlink -f "$1"); H=$(cd "$(dirname "$0")" && pwd); S=$H/../physical/ot_qfd_ucie_six_five.sv; V=${VERILATOR:-/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin/verilator}; rc=0
if [ -n "${2:-}" ]; then "$V" -E -P "$2" | tr -s ' \n' '\n\n' | grep -v '^$' > "$OUT/a"; "$V" -E -P "$S" | sed 's/wire rfa_n=rst_n;//; s/assign phy_rst_n=rfa_n;//; s/negedge rfa_n/negedge rst_n/g; s/!rfa_n/!rst_n/g; /output wire phy_rst_n/d; s/output reg fdi_fault,$/output reg fdi_fault/' | tr -s ' \n' '\n\n' | grep -v '^$' > "$OUT/b"
 cmp -s "$OUT/a" "$OUT/b" && echo "default form: same text" || { echo "RST_BLK_FAIL default form differs"; rc=1; }; fi
"$V" -E -P "$S" | sed 's/module qfd_ucie_six_five\b/module qfd_ucie_six_five_old/' > "$OUT/old.sv"
for m in 0 7; do "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -O3 -DOT_UCIE_RST_BLK -GMUT=$m --top-module tb_ucie_rst_blk --Mdir "$OUT/obj$m" -o sim "$H/tb_ucie_rst_blk.sv" "$OUT/old.sv" "$S" > "$OUT/build$m.log" 2>&1 || { tail -5 "$OUT/build$m.log"; exit 3; }
 r=$("$OUT/obj$m/sim" | grep END || echo "no END"); echo "MUT $m: $r"
 if [ $m = 0 ]; then echo "$r" | grep -q " different 0 faults 0 " || { echo "RST_BLK_FAIL"; rc=1; }; else echo "$r" | grep -qE " different [1-9]" || { echo "RST_BLK_FAIL late release not found"; rc=1; }; fi; done
[ $rc = 0 ] && echo UCIE_RST_BLK_PASS; exit $rc

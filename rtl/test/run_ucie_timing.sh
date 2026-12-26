#!/bin/bash
# run_ucie_timing.sh OUT [OLD.sv]     UCIe gearbox: status through the block clock, selects half a period earlier (define OT_UCIE_TIMING, 2026-12-26)
#  1 without the define the source is token for token OLD.sv (if given)
#  2 lockstep without / with it: 30 release points, clean traffic and five injected faults; 3 a select one word late (MUT 8 RX, 9 TX) or an RX beat late (MUT 10) must be found
set -eu
OUT=$(mkdir -p "$1" && readlink -f "$1"); H=$(cd "$(dirname "$0")" && pwd); S=$H/../physical/ot_qfd_ucie_six_five.sv; V=${VERILATOR:-/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin/verilator}; rc=0
tok(){ tr -d ' \n\t' < "$1" | sed 's/;/;\n/g'; }
if [ -n "${2:-}" ]; then for d in "" -DOT_UCIE_RST_BLK; do "$V" -E -P $d "$2" > "$OUT/a"; "$V" -E -P $d "$S" > "$OUT/b"
 [ "$(tok "$OUT/a")" = "$(tok "$OUT/b")" ] && echo "without the define ($d): same text" || { echo "UCIE_TIMING_FAIL default form differs"; rc=1; }; done; fi
"$V" -E -P -DOT_UCIE_RST_BLK "$S" | sed 's/module qfd_ucie_six_five\b/module qfd_ucie_six_five_old/' > "$OUT/old.sv"
for m in 0 8 9 10; do "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style -O3 -DOT_UCIE_RST_BLK -DOT_UCIE_TIMING -GMUT=$m --top-module tb_ucie_timing --Mdir "$OUT/obj$m" -o sim "$H/tb_ucie_timing.sv" "$OUT/old.sv" "$S" > "$OUT/build$m.log" 2>&1 || { tail -5 "$OUT/build$m.log"; exit 3; }
 r=$("$OUT/obj$m/sim" | grep -E "END|MISS" || echo "no END"); echo "MUT $m: $r"
 if [ $m = 0 ]; then echo "$r" | grep -q " different 0 false_faults 0 missed_faults 0 .* tx_up_bad 0$" || { echo "UCIE_TIMING_FAIL"; rc=1; }; else echo "$r" | grep -qE " different [1-9]" || { echo "UCIE_TIMING_FAIL late select not found"; rc=1; }; fi; done
[ $rc = 0 ] && echo UCIE_TIMING_PASS; exit $rc

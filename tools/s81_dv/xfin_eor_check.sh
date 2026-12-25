#!/bin/bash
# Compare only XFIN arbitration, capture and reset. Icarus -i leaves the
# omitted child instances undriven so the bench can supply all four results.
set -euo pipefail
cd "$(dirname "$0")/../.."
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
sed -n '/^module ot_s81dv_xfin #/,/^endmodule/p' rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv > "$d/xfin.sv"
test "$(grep -c '^module ot_s81dv_xfin #' "$d/xfin.sv")" = 1
compile() {
    iverilog -g2012 -i -s tb_xfin_eor -o "$d/sim" "$@" "$d/xfin.sv" tools/s81_dv/tb_xfin_eor.sv
}
compile
vvp "$d/sim" | tee "$d/base.log"
grep -q "^PASS between-edge reset" "$d/base.log"
grep -q '^PASS cycles 80000 ' "$d/base.log"
compile -DOT_S81DV_MUT_EOQ
if vvp "$d/sim" > "$d/negative.log"; then
    echo 'Missing kk delay was not detected' >&2
    exit 1
fi
grep 'XFIN mismatch' "$d/negative.log"

#!/usr/bin/env bash
set -euo pipefail
base=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
sha256sum "$base"/6_final.{odb,spef} constraint.sdc vclk_ff.sdc macros/*.lib > routed-timing.inputs.sha256
bash measure.sh final
for corner in tt ff; do
    grep '^OT_TAP_RC ' "final-u0-$corner.log"
    test -s "final-u0-$corner-taps.tsv"
    python3 tap_window_measure.py --type kv3_hgcol_ea --log "final-u0-$corner.log" --out "routed-$corner-tap-windows.json"
done
sha256sum -c --quiet routed-timing.inputs.sha256

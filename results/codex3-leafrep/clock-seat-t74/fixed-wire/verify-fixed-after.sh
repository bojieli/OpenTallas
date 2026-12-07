#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
uid=$(id -u)
test "$uid" -ne 0
base=asap7/dp_ot_s81sl_leaf__t74/base
route="$PWD/kit/run/results/$base"
out=$(mktemp -d "$PWD/evidence/fixed-after.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
for stage in 5_1_grt 5_2_route; do
    docker run --rm --user "$uid:$(id -g)" --cpus 2 -e HOME=/tmp \
        -v "$PWD:/arm:ro" -v "$route:/route:ro" -v "$out:/out" \
        -e ODB_INPUT="/route/$stage.odb" -e WIRE_STREAM="/out/$stage.wires" \
        openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 2 -no_init -exit /arm/verify-fixed-after.tcl' \
        > "$out/$stage.log" 2>&1
    grep '^FIXED_WIRE_STREAM_COMPLETE 286976$' "$out/$stage.log"
done
cmp "$out/5_1_grt.wires" "$out/5_2_route.wires"
sha256sum "$route/5_1_grt.odb" "$route/5_2_route.odb" "$out/"*.wires > "$out/sha256"
printf '%s\n' 'FIXED_WIRE_POSTCHECK PASS 286976 exact opcode and data streams'

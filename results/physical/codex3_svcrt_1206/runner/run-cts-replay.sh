#!/bin/bash
set -euo pipefail
source ./require-fleet.sh
w=$(pwd)
out="$w/synth"
k="$out/kit"
b="$k/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
l="$k/run/logs/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
grep -Fq 'OT_CLOCK_FAMILY: missing unique active clock edge' "$l/4_1_cts.log"
for ext in odb sdc; do
    test -s "$b/4_1_before_tap_balance.$ext"
    test ! -e "$b/4_1_replayed_cts.$ext"
done
test -s "$k/cts_post_after_subtree.tcl"
# Reuse the native setup through its load_design boundary, including the
# legalization fallback and stage-variable initialization.
prelude="$k/cts_replay_prelude.tcl"
grep -Fxq 'load_design 3_place.odb 3_place.sdc' "$out/flow-scripts/cts.tcl"
sed -n '/^load_design 3_place\.odb 3_place\.sdc$/q;p' "$out/flow-scripts/cts.tcl" > "$prelude"
test -s "$prelude"
exec docker run --rm --user "$(id -u):$(id -g)" --cpus=8 --memory=48g --memory-swap=48g \
    -v "$k:/work" -v "$out/flow-scripts:/OpenROAD-flow-scripts/flow/scripts" \
    -v "$w/cts-replay.tcl:/cts-replay.tcl:ro" \
    -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock \
    make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 RUN_SCRIPT=/cts-replay.tcl run

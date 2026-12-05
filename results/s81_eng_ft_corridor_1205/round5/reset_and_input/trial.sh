#!/bin/bash
set -eu
k=$(cd "$(dirname "$0")" && pwd)
docker run --rm --user "$(id -u):$(id -g)" -v "$k:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash /work/inner.sh > "$k/physical.log" 2>&1
grep -q '^OT_PREGRT_FF_HOLD after wns' "$k/port-repair.log"

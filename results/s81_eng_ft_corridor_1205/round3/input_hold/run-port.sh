#!/bin/bash
set -eu
k=$(cd "$(dirname "$0")" && pwd)
exec 9>"$k/port-repair.lock"
flock -n 9 || exit 0
if test -s "$k/input.odb" && grep -q "^OT_PREGRT_FF_HOLD after wns " "$k/port-repair.log" 2>/dev/null; then exit 0; fi
docker run --rm --user "$(id -u):$(id -g)" -v "$k:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash /work/inner.sh > "$k/port-repair.log" 2>&1
test -s "$k/input.odb"
grep -q "^OT_PREGRT_FF_HOLD after wns " "$k/port-repair.log"

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
printf '%s  %s\n' \
    88b95f7e950fe3642396f7f15f4d5732f693f4ea03d174040cba35385a5faf34 seed/5_1_grt.odb \
    0f5f53271e56af9f9d5569400e242488546e2aa098926ac4cd1bf760be3bf8de "kit/run/results/$base/5_1_grt.sdc" | sha256sum -c
uid=$(id -u)
test "$uid" -ne 0
image=openroad/orfs:asap7lock
common=(docker run --rm --user "$uid:$(id -g)" --cpus 8 -e HOME=/tmp -v "$PWD/kit:/work" -w /OpenROAD-flow-scripts/flow)
"${common[@]}" -v "$PWD:/arm:ro" -v "$PWD/seed:/seed:ro" -v "$PWD/kit/run/results/$base:/out" \
    "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 8 -no_init -exit /arm/freeze-existing.tcl' \
    > freeze-existing.log 2>&1
grep -q '^FIXED_EXISTING_COMPLETE ' freeze-existing.log
sha256sum "kit/run/results/$base/5_1_grt."{odb,sdc} > fixed-grt.sha256
"${common[@]}" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-5_2_route' \
    > route.log 2>&1
test -s "kit/run/results/$base/5_2_route.odb"
test -s "kit/run/logs/$base/5_2_route.json"

#!/bin/bash
set -euo pipefail
base=asap7/dp_ot_s81sl_leaf__t74/base
python3 bind_pins.py > frozen_pins.tsv
sha256sum "kit/run/results/$base/6_final.odb" kit/plan_pins.json kit/constraint.sdc > input.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus 8 -e HOME=/tmp \
    -v "$PWD/kit:/work:ro" -v "$PWD/kit/run/results/$base:/db" -v "$PWD:/job:ro" \
    -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
    set -euo pipefail
    source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
    export RCX_RULES=$(make --no-print-directory -s DESIGN_CONFIG=/work/config.mk print-RCX_RULES | sed -n "s/^RCX_RULES *[:=] *//p" | tail -1)
    test -s "$RCX_RULES"
    sha256sum "$RCX_RULES"
    exec openroad -threads 8 -no_init -exit /job/extract.tcl' > extract.log 2>&1
test -s "kit/run/results/$base/6_final.spef"
grep -qx 'RCX_ODB_CLOCK_SITES_MATCH 137' extract.log

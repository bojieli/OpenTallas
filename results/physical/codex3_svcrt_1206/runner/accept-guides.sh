#!/bin/bash
set -euo pipefail
test "$(id -u)" = 1000
test -n "${OT_HEAVY_UNIT:-}"
test "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker
printf '%s  %s\n' 7890bb6289bfe785ae061415eea87aaa0d591caa75184be8ffc034c2075201fc prepared_grt.odb | sha256sum --check
test ! -e accepted_grt.odb
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp --cpus=4 --memory=40g --memory-swap=40g \
    -v "$PWD:/probe" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit /probe/accept-guides.tcl
sha256sum accepted_grt.odb

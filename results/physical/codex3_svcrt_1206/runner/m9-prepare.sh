#!/bin/bash
set -euo pipefail
test "$(id -u)" = 1000
test -n "${OT_HEAVY_UNIT:-}"
test "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker
donor=/srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/kit
printf '%s  %s\n' ec5c24a22a2ef3750b9617df8053fb96b9d6c4053de82717fa87402e84a9de60 candidate.odb | sha256sum --check
test ! -e prepared_grt.odb
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp --cpus=4 --memory=18g --memory-swap=18g \
    -v "$PWD:/probe" -v "$donor:/kit:ro" -v "$donor:/work:ro" openroad/orfs:asap7lock bash -c '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
test -s /kit/grt_post.tcl
openroad -no_init -exit /probe/m9-prepare.tcl
'
sha256sum prepared_grt.odb

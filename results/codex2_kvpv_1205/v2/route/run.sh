#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2
test "$(id -u)" != 0
exec docker run --rm --user 1000:1000 --cpus=16 --memory=96g --memory-swap=96g -v "$PWD:/out" -v "$PWD/kit:/work" -e HOME=/tmp -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot6 bash /out/container-route.sh

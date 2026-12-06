#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/v2-central
test "$(id -u)" != 0
test -s seat.json && test -s persistence.json
exec docker run --rm --user 1000:1000 --cpus=16 --memory=96g --memory-swap=96g -e HOME=/tmp -w /OpenROAD-flow-scripts/flow -v "$PWD:/out" -v "$PWD/kit:/work" openroad/orfs:asap7lock-ot6 bash /out/central_inner.sh

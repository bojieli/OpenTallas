#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/clock
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc13 --dir "$PWD" --mem 64 --threads 12 -- bash access_retry3/run.sh

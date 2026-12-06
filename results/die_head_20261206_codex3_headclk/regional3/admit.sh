#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/clock
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc13 --dir "$PWD" --mem 40 --threads 12 -- bash regional3/run.sh

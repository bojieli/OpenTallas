#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_drt3
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc9 --dir "$PWD" --mem 48 --threads 12 -- bash prep_and_run.sh

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 72 --threads 12 --hosts epyc10 --dir "$PWD" -- bash route.sh > reroute.otrun.log 2>&1

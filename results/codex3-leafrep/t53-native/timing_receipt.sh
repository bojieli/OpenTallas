#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
while ! grep -Eq '^ot-run: (RAN on|NOT RUN)' timing.otrun.log 2>/dev/null; do
    if grep -Eq '^ot-run: (RAN on .*exit [1-9][0-9]*|NOT RUN)' reroute.otrun.log finish.otrun.log clock_def.otrun.log 2>/dev/null; then exit 1; fi
    sleep 30
done
ot-run --mem 8 --threads 1 --hosts epyc8 --dir "$PWD" -- python3 ../stage2.py "$PWD" > stage2.otrun.log 2>&1

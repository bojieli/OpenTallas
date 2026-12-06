#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=$1
until grep -Eq '^ot-run: (RAN on|NOT RUN)' stage2.otrun.log 2>/dev/null; do
    if grep -Eq '^ot-run: (NOT RUN|RAN on .*exit [2-9][0-9]*)' reroute.otrun.log 2>/dev/null; then
        exit 1
    fi
    sleep 30
done
grep -Eq '^ot-run: RAN on .*exit 0$' stage2.otrun.log
grep -Eq '^  "timing_pass": true,' stage2.otrun.log || exit 0
for stage in short merged; do
    until grep -Eq '^ot-run: (RAN on|NOT RUN)' "$stage.otrun.log" 2>/dev/null; do sleep 30; done
    grep -Eq '^ot-run: RAN on .*exit 0$' "$stage.otrun.log"
done
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 8 --threads 1 --hosts "$host" --dir "$PWD" -- python3 "$PWD/academic_export.py" "$PWD" > export.otrun.log 2>&1
grep '^SIGNED_EXPORT_MANIFEST=' export.otrun.log

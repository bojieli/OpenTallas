#!/bin/bash
# chain_spine.sh <gendir> <module>: route stage, then stage-1 export in the same job (run dirs are deleted soon after a job ends)
cd "$1" || exit 90
OT_ALLOW_RESYNTH=1 bash run_kit.sh "$2" route 32 16 > stage_route.out 2>&1; rc=$?
echo "stage rc $rc $(hostname -s) $(date -u +%T)" >> stage_route.out
bash /srv/opentallas-scratch2/claude/TILES2/spine_export.sh "$1/$2" "$2" >> export.log 2>&1
exit $rc

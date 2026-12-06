#!/bin/bash
# chain_spine.sh <gendir> <module>: route stage, then stage-1 export in the same job
cd "$1" || exit 90
OT_ALLOW_RESYNTH=1 bash run_stage.sh route; rc=$?
echo "stage rc $rc $(hostname -s) $(date -u +%T)" >> stage_route.out
bash /srv/opentallas-scratch2/claude/TILES2/etile_export.sh "$1/$2" "$2" >> export.log 2>&1
exit $rc

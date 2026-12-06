#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK/clock
cd "$D"
export OT_RUN_NO_SCRATCH2=1
/home/ubuntu/.local/bin/ot-run --hosts epyc9 --dir "$PWD" --mem 96 --threads 6 -- bash regional5/run.sh
for f in combo_drt.odb combo_TT.spef combo_FF.spef tap_arrivals_TT.json tap_arrivals_FF.json; do
  rsync -a -e 'ssh -o ConnectTimeout=90' "out/$f" "epyc13:$D/out/$f"
done
for f in obstruction_scope.json obstruction_coverage.json route.log combo_drc.rpt extract_TT.log extract_FF.log; do
  rsync -a -e 'ssh -o ConnectTimeout=90' "regional5/$f" "epyc13:$D/regional5/$f"
done
rsync -a -e 'ssh -o ConnectTimeout=90' out/extracted.sha256 "epyc13:$D/out/extracted.sha256"

#!/bin/bash
# Hub relay of a resumed child result. Preserve the epyc9 attempt and verdict.
set -euo pipefail
lane=/srv/opentallas-scratch2/claude/CODEX3-PAIRABS
out=$1
master=$2
while true; do
  if ssh -o ConnectTimeout=10 epyc13 "cd $lane && test -s $out/5_2_route.odb && test -s $out/5_2_route.def && test -s $out/5_2_route.json && test -s $out/$master.reharden.exact.lef"; then
    break
  fi
  status=$(ssh -o ConnectTimeout=10 epyc13 "tail -n 5 $lane/$out/job.log" || true)
  if grep -Eq 'ot-run: (RAN on|NOT RUN|NOT COMPLETED)' <<<"$status"; then
    echo "$status" >&2
    exit 1
  fi
  sleep 45
done
ssh -o ConnectTimeout=90 epyc9 "mkdir -p $lane/$out"
scp -3 -q -o ConnectTimeout=90 "epyc13:$lane/$out/5_2_route.odb" \
  "epyc13:$lane/$out/5_2_route.def" "epyc13:$lane/$out/5_2_route.json" \
  "epyc13:$lane/$out/$master.reharden.exact.lef" "epyc9:$lane/$out/"
ssh -o ConnectTimeout=90 epyc9 "touch $lane/$out/relayed"

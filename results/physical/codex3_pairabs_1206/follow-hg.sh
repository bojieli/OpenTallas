#!/bin/bash
# Hub follower. Only the lane's private paths are written.
set -euo pipefail
lane=/srv/opentallas-scratch2/claude/CODEX3-PAIRABS
cd "$lane"
while true; do
  status=$(ssh -o ConnectTimeout=10 epyc9 "tail -n 3 $lane/hg-views.log" || true)
  if grep -q 'ot-run: RAN on epyc9.*exit 0' <<< "$status"; then break; fi
  if grep -Eq 'ot-run: (RAN on epyc9|NOT RUN|NOT COMPLETED)' <<< "$status"; then
    printf '%s\n' "$status" >&2
    exit 1
  fi
  sleep 45
done
ssh -o ConnectTimeout=90 epyc9 "cd $lane && ot-run --hosts localhost --mem 10 --threads 1 --dir $lane -- bash hg-obstructions.sh"
scp -3 -q -o ConnectTimeout=90 "epyc9:$lane/input/hg.exact.tsv" "epyc13:$lane/input/"
ssh -o ConnectTimeout=90 epyc13 "cd $lane && mkdir -p hg-exact && exec ot-run --hosts localhost --mem 145 --threads 8 --dir $lane -- env PAIR_TRANSITION=edge_outline bash run-arm.sh hg exact hg-exact >hg-exact/job.log 2>&1"

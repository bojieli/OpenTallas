#!/bin/bash
# Hub follower for the physical M5 re-hardened child arm.
set -euo pipefail
lane=/srv/opentallas-scratch2/claude/CODEX3-PAIRABS
cd "$lane"
while true; do
  status=$(ssh -o ConnectTimeout=10 epyc9 "cd $lane && bash upper-ready.sh") || status=retry
  if [[ "$status" = ready ]]; then break; fi
  if [[ "$status" = failed* ]]; then echo "$status" >&2; exit 1; fi
  sleep 45
done
ssh -o ConnectTimeout=90 epyc9 "cd $lane && ot-run --hosts localhost --mem 12 --threads 1 --dir $lane -- bash upper-collect.sh"
scp -3 -q -o ConnectTimeout=90 "epyc9:$lane/input/hg.upper.tsv" "epyc13:$lane/input/"
ssh -o ConnectTimeout=90 epyc13 "cd $lane && mkdir -p hg-upper && exec ot-run --hosts localhost --mem 110 --threads 8 --dir $lane -- env PAIR_TRANSITION=edge_outline bash run-arm.sh hg upper hg-upper >hg-upper/job.log 2>&1"

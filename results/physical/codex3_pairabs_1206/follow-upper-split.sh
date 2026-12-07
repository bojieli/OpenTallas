#!/bin/bash
set -euo pipefail
lane=$PWD
while true; do
  ready=0
  for out in hg-reharden{,-e1,-e2,-e5,-e6}-retry; do
    if [[ -e $out/external_retry && ! -e $out/relayed ]]; then continue; fi
    set -- "$out"/*.reharden.exact.lef
    if [[ -s "$out/5_2_route.odb" && -s "$out/5_2_route.json" && -s "$out/5_2_route.def" && -s $1 ]]; then
      ready=$((ready + 1))
    fi
  done
  if [[ $ready = 5 ]]; then break; fi
  sleep 45
done
ot-run --hosts localhost --mem 12 --threads 1 --dir "$lane" -- bash upper-collect.sh
mkdir -p hg-upper
exec ot-run --hosts localhost --mem 110 --threads 8 --dir "$lane" -- env PAIR_TRANSITION=edge_outline bash run-arm.sh hg upper hg-upper >hg-upper/job.log 2>&1

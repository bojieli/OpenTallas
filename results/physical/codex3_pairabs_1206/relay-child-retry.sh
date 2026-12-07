#!/bin/bash
set -euo pipefail
lane=$PWD
out=$1
master=$2
while [[ ! -s $out/5_2_route.odb || ! -s $out/5_2_route.def || ! -s $out/5_2_route.json || ! -s $out/$master.reharden.exact.lef ]]; do
  if grep -Eq 'ot-run: (RAN on|NOT RUN|NOT COMPLETED)' "$out/job.log"; then
    tail -n 5 "$out/job.log"
    exit 1
  fi
  sleep 45
done
scp -q -o ConnectTimeout=90 "$out"/5_2_route.{odb,def,json} "$out/$master.reharden.exact.lef" "epyc13:$lane/$out/"
ssh -o ConnectTimeout=90 epyc13 "touch $lane/$out/relayed"

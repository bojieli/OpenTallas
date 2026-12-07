#!/bin/bash
set -euo pipefail
lane=$PWD
out=$1
while [[ ! -s $out/5_2_route.odb || ! -s $out/5_2_route.def || ! -s $out/5_2_route.json ]]; do
  if grep -Eq 'ot-run: (RAN on|NOT RUN|NOT COMPLETED)' "$out/job.log"; then
    tail -n 6 "$out/job.log"
    exit 1
  fi
  sleep 45
done
exec ot-run --hosts localhost --mem 24 --threads 4 --dir "$lane" -- bash child-export.sh "$out"

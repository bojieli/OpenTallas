#!/bin/bash
set -euo pipefail
for out in hg-reharden hg-reharden-e{1,2,5,6}; do
  if [[ -e $out/resume_on_epyc13 ]]; then
    out="$out-resume"
    if [[ ! -e $out/relayed ]]; then
      echo pending
      exit 0
    fi
  fi
  set -- "$out"/*.reharden.exact.lef
  if [[ -s "$out/5_2_route.odb" && -s "$out/5_2_route.json" && -s "$out/5_2_route.def" && -s $1 ]]; then
    continue
  fi
  if grep -Eq 'ot-run: (RAN on|NOT RUN|NOT COMPLETED)' "$out/job.log"; then
    echo "failed $out ended before writing ODB, DEF, metrics and LEF"
    exit 0
  fi
  echo pending
  exit 0
done
echo ready

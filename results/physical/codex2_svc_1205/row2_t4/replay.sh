#!/bin/bash
set -euo pipefail
test -f pinned-inputs.sha256
test -f row2/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/3_place.odb
for tuple in "macro3 36 4" "pg 42 6" "select-v2 30 4" "pclone-shelf 36 4" "fstart 32 4" "integrated 36 4" "last 32 4" "ff 36 4"; do
  read -r name mem threads <<< "$tuple"
  log="replay-$name.log"
  if [[ -e $log ]]; then
    echo "Existing replay log $log; use a fresh replay directory" >&2
    exit 1
  fi
  ot-run --hosts epyc8 --mem "$mem" --threads "$threads" --dir "$PWD" -- bash "run-$name.sh" > "$log" 2>&1
done

#!/bin/bash
set -euo pipefail
host=$1
timing_unit=$2
receipt=rebalanced/signoff/signoff.json
while ! python3 -I -B -c 'import json, sys; json.load(open(sys.argv[1]))' "$receipt" 2>/dev/null; do
  if ! systemctl --user is-active --quiet "$timing_unit"; then
    test -s "$receipt" || { echo "$timing_unit finished without a timing receipt" >&2; exit 1; }
    python3 -I -B -c 'import json, sys; json.load(open(sys.argv[1]))' "$receipt"
    break
  fi
  sleep 30
done
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts "$host" --dir "$PWD" --mem 48 --threads 8 -- bash run_merged.sh kit

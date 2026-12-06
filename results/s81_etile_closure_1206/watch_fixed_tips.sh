#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
route=etile_fixed_tips
while [[ ! -s "$route/routed.sha256" ]]; do
  state=$(systemctl --user show oth-ubuntu-86395-1796552932.scope -p ActiveState --value)
  if [[ "$state" != active && ! -s "$route/routed.sha256" ]]; then
    echo "ETILE fixed-tip route exited before sealing."
    exit 1
  fi
  sleep 15
done
sha256sum -c "$route/routed.sha256"
python3 -I - "$route/5_2_route.json" <<'PY'
import json, sys
from pathlib import Path
metrics = json.loads(Path(sys.argv[1]).read_text())
assert metrics["detailedroute__route__drc_errors"] == 0, metrics
assert metrics["detailedroute__antenna__violating__nets"] == 0, metrics
PY
start() {
  local log=$1 memory=$2 threads=$3
  shift 3
  nohup ot-run --hosts epyc13 --dir "$PWD" --mem "$memory" --threads "$threads" -- bash "$@" > "$log" 2>&1 </dev/null &
  echo "$log submitted as client $!"
}
start fixed_tips_fresh.otrun.log 28 8 jobs/verify_route.sh "$route" fresh
start fixed_tips_shorts.otrun.log 32 4 jobs/verify_route.sh "$route" shorts
start fixed_tips_taps.otrun.log 20 4 jobs/check_tap_keys.sh "$route/5_2_route.odb" fixed_tips
start fixed_tips_export.otrun.log 38 8 jobs/finalize_fixed_tips.sh
for ((attempt=0; attempt<720; attempt++)); do
  if [[ -f etile_fixed_tips_export/native_binding_complete ]]; then
    start fixed_tips_merge.otrun.log 44 12 jobs/merge_fixed_tips.sh
    exit
  fi
  sleep 15
done
echo "ETILE export did not create the native route binding."
exit 1

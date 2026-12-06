#!/usr/bin/env bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
arm=${1:?arm}
[[ "$arm" =~ ^[a-zA-Z0-9_-]+$ ]]
o=$d/$arm
run() {
  local step=$1 mem=$2 threads=$3 log=$o/job_$1.log
  ssh -o ConnectTimeout=90 intel2 "OT_LANE=CODEX2-SERDES ~/.local/bin/ot-run --hosts epyc9 --no-spill --dir $d --mem $mem --threads $threads -- bash $d/scripts/post.sh $arm $step" > "$log" 2>&1 &
  local pid=$! unit=""
  while kill -0 "$pid" 2>/dev/null; do
    unit=$(sed -nE 's/^ot-heavy: admitted .* as (oth-[^ ]+) after .*/\1/p' "$log" | head -1)
    [[ -n "$unit" ]] && break
    sleep 4
  done
  if [[ -n "$unit" ]]; then
    printf -- '- %s. t13 %s %s on epyc9 unit %s, outputs %s.\n' "$(TZ=America/Los_Angeles date '+%F %R %Z')" "$arm" "$step" "$unit" "$o" | ssh -o ConnectTimeout=90 intel2 'cat >> ~/coord/lanes/posts/CODEX2-SERDES.md'
  fi
  wait "$pid"
}
while ! grep -q '^CAPSKEW_ROUTE_DONE' "$o/route.log"; do
  if grep -qE '^\[ERROR|^Error:' "$o/route.log"; then exit 1; fi
  sleep 45
done
test -s "$o/5_2_route.odb"
test -s "$o/5_2_route.json"
test -f "$o/unrouted.txt"
test ! -s "$o/unrouted.txt"
run export 72 8
pids=()
specs=('TT 48 4' 'FF 48 4' 'drc 72 8' 'scan 96 1')
if [[ $arm == combined || $arm == m5 ]]; then
  specs=('TT 48 4' 'FF 48 4' 'drc 72 8' 'native 128 8' 'merged 72 4')
fi
for spec in "${specs[@]}"; do
  read -r step mem threads <<< "$spec"
  run "$step" "$mem" "$threads" & pids+=("$!")
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
exit "$rc"

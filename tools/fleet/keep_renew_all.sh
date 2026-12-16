#!/bin/bash
# FLEET R41: run keep_renew.py (next to this script) on every host.  Hub cron, every 10 min: keep_renew_all.sh --apply
# Hosts run in parallel (each still capped at 280 s), one pass at a time (flock), and a host whose run failed or was killed says so with its rc.
MODE="${1:-}"
KR="$(dirname "$(readlink -f "$0")")/keep_renew.py"
exec 9>"${TMPDIR:-/tmp}/keep_renew_all.lock"
flock -n 9 || { echo "keep_renew_all: previous pass still running, skipped"; exit 0; }
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
HOSTS="epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3 hub"
for h in $HOSTS; do
  (
    if [ $h = hub ]; then timeout 280 python3 "$KR" ${MODE:+"$MODE"} > "$out/$h" 2> "$out/$h.err"
    else timeout 280 ssh -o BatchMode=yes $h "python3 - $MODE" < "$KR" > "$out/$h" 2> "$out/$h.err"; fi
    echo $? > "$out/$h.rc"
  ) &
done
wait
for h in $HOSTS; do
  rc=$(cat "$out/$h.rc" 2>/dev/null || echo "?")
  if [ "$rc" = 0 ]; then echo "$h $(cat "$out/$h")"
  else echo "$h FAILED rc=$rc $(tail -c 300 "$out/$h.err" | tr '\n' ' ')"; fi
done

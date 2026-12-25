#!/bin/bash
# FLEET R41: run keep_renew.py (next to this script) on every host.  Hub cron, every 10 min: keep_renew_all.sh --apply
# Hosts run in parallel (each still capped at 280 s), one pass at a time (flock), and a host whose run failed or was killed says so with its rc.
MODE="${1:-}"
KR="$(dirname "$(readlink -f "$0")")/keep_renew.py"
exec 9>"${TMPDIR:-/tmp}/keep_renew_all.lock"
flock -n 9 || { echo "keep_renew_all: previous pass still running, skipped"; exit 0; }
# FLEET-FIX 12-17: KEEP_RENEW_REGISTRY=1 passes the live lanes of the hub's lanes/LIVE-LANES.tsv (rebuilt hourly by class_track/live_lanes_refresh.sh: live = posted in the
# last 6 h or named in live_spec.tsv) so keep_renew creates no NEW auto marker in a lane the registry does not list.  Off by default; ignored (fail open) when the file
# is missing, empty or older than 3 h, or a name has an unusual character.
REG=""
if [ "${KEEP_RENEW_REGISTRY:-0}" = 1 ]; then
  F="${LIVE_LANES_TSV:-$HOME/coord/lanes/LIVE-LANES.tsv}"
  if [ -s "$F" ] && [ $(( $(date +%s) - $(stat -c %Y "$F") )) -lt 10800 ]; then
    REG=$(awk -F'\t' 'NR>1 && $6=="live" && $1 ~ /^[A-Za-z0-9_.-]+$/ {printf "%s%s", (n++?",":""), $1}' "$F")
  fi
fi
out=$(mktemp -d)
# FLEET-FIX 12-17: keep_renew imports ot_marker, and `ssh host python3 -` has no sibling modules: since MARKER-READ-1216 every build host failed with
# ModuleNotFoundError (keep-renew-last.json: epyc7 .. intel3 FAILED rc=1) and only the hub renewed anything.  The module travels in front of the script.
OM="$(dirname "$KR")/ot_marker.py"
{ printf 'import base64, sys, types\n_m = types.ModuleType("ot_marker")\nexec(compile(base64.b64decode("%s").decode(), "ot_marker.py", "exec"), _m.__dict__)\nsys.modules["ot_marker"] = _m\n' "$(base64 -w0 "$OM")"; cat "$KR"; } > "$out/payload.py"
trap 'rm -rf "$out"' EXIT
HOSTS="epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3 hub"
for h in $HOSTS; do
  (
    if [ $h = hub ]; then timeout 280 python3 "$KR" --role hub ${MODE:+"$MODE"} ${REG:+--live-lanes-csv "$REG"} > "$out/$h" 2> "$out/$h.err"
    else timeout 280 ssh -o BatchMode=yes $h "python3 - --role build $MODE ${REG:+--live-lanes-csv $REG}" < "$out/payload.py" > "$out/$h" 2> "$out/$h.err"; fi
    echo $? > "$out/$h.rc"
  ) &
done
wait
for h in $HOSTS; do
  rc=$(cat "$out/$h.rc" 2>/dev/null || echo "?")
  if [ "$rc" = 0 ]; then echo "$h $(cat "$out/$h")"
  else echo "$h FAILED rc=$rc $(tail -c 300 "$out/$h.err" | tr '\n' ' ')"; fi
done

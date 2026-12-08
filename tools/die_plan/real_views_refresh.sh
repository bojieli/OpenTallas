#!/bin/bash
# DIE-TIMING 11-30: refresh the die-STA real-view digest store from the signed export and replicate it to the fleet.
# Runs on the host holding the signed export (rtx-pro); unchanged records reuse their pins, so a repeat run is seconds.
#   real_views_refresh.sh [EXPORT [HOST ...]]
set -u; export PYTHONDONTWRITEBYTECODE=1
H=$(cd "$(dirname "$0")" && pwd); E=${1:-$HOME/signed-export-1114}; shift $(( $# ? 1 : 0 ))
hosts=${*:-intel2 intel1 epyc2 epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3}
S=${REAL_VIEWS_STORE:-$HOME/.local/state/real-views}; mkdir -p "$S"; rc=0
exec 9>"$S/.refresh.lock"; flock -n 9 || exit 0
for d in s81 s81_head qwen_compute qwen_kvsys; do
  nice -n 10 ionice -c3 python3 -I "$H/real_views.py" digest "$E" --die $d --out "$S/digest_$d.json" --jobs 4 || rc=1
done
for h in $hosts; do
  for f in "$S"/digest_*.json; do n=$(basename "$f"); s=$(sha256sum "$f" | cut -c1-64)
    r=$(timeout 30 ssh -n -o ControlPath=none -o ConnectTimeout=15 -o BatchMode=yes $h "mkdir -p .local/state/real-views; sha256sum .local/state/real-views/$n 2>/dev/null | cut -c1-64") || { echo "SKIP $h unreachable"; rc=1; break; }
    [ "$r" = "$s" ] && continue
    timeout 600 scp -q -o ControlPath=none -o ConnectTimeout=15 -o BatchMode=yes "$f" "$h:.local/state/real-views/.$n.tmp" &&
      timeout 30 ssh -n -o ControlPath=none -o ConnectTimeout=15 -o BatchMode=yes $h "mv .local/state/real-views/.$n.tmp .local/state/real-views/$n" && echo "PUSH $h $n" || { echo "FAIL $h $n"; rc=1; }
  done
done
exit $rc

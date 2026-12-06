#!/bin/bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/m5
unit=${1:?exact unit}
post() {
  printf -- '- %s [CODEX2-SERDES] epyc7 %s, t13 merged-spacing repair: %s\n' "$(TZ=America/Los_Angeles date '+%F %R %Z')" "$unit" "$*" | ssh -o ConnectTimeout=90 intel2 'cat >> ~/coord/lanes/posts/CODEX2-SERDES.md'
}
last=$SECONDS
until grep -qs '^CAPSKEW_ROUTE_DONE' "$o/route.log"; do
  if grep -qsE '^\[ERROR|^Error:|^Traceback|^AssertionError' "$o/route.log"; then post "router reported a failure; see m5/route.log"; exit 1; fi
  if (( SECONDS-last >= 1800 )); then post "$(tail -n 2 "$o/route.log" | head -c 220)" || true; last=$SECONDS; fi
  sleep 45
done
test -s "$o/5_2_route.odb"
test -f "$o/unrouted.txt" && test ! -s "$o/unrouted.txt"
for i in {1..12}; do test -s "$o/5_2_route.json" && break; sleep 5; done
test -s "$o/5_2_route.json"
transfer() {
  until rsync -a -e 'ssh -o ConnectTimeout=90' "$@" "epyc9:$o/"; do sleep 45; done
}
transfer "$o/5_2_route.odb" "$o/5_2_route.json" "$o/5_route_drc.rpt" "$o/unrouted.txt"
transfer "$o/route.log"
post "full routed database and router records ready on epyc9/m5 for export, fresh checks and native sign-off."

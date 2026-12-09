#!/bin/bash
# stopmine.sh DIR UNIT... : stop my named user units on this host, then any container whose /work mount is exactly DIR (my own kit dir)
D=$1; shift
for u in "$@"; do systemctl --user stop $u 2>/dev/null && echo "stopped $u"; done
sleep 3
for c in $(docker ps --format '{{.Names}}'); do
  m=$(docker inspect $c --format '{{range .Mounts}}{{if eq .Destination "/work"}}{{.Source}}{{end}}{{end}}' 2>/dev/null)
  [ "$m" = "$D" ] && { ot-heavy-stop --match $c --who KV-PV --reason "owner 12-08 stack change: old 14-layer build" 2>&1 | grep -v OT-KILL-LEDGER | tail -2; }
done

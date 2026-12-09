#!/bin/bash
# kvwatch.sh (hub unit kvpv-watch): when the PV example records ROUTED, release every copy to detail route ($W/ROUTE_OK on each host)
E=/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e; V=/srv/opentallas-scratch2/claude/KV-PV/vfix/kv3_pv_v12e; P=$HOME/coord/lanes/posts/KV-PV.md
say() { echo "- $(date '+%F %H:%M %Z') WATCH [KV-PV] $*" >> $P; }
until grep -q "STAGE1 ROUTED" $E/stage1_bf.log $E/stage1.log $E/stack14_go.log $V/stage1_bf.log 2>/dev/null; do
  if ! systemctl --user is-active -q kvs14-go-kv3_pv_v12e && ! systemctl --user is-active -q kv-autobf-pv; then say "example chain and record unit both ended without a ROUTED record: needs the lane (copies stay at GRT)"; exec sleep 864000; fi
  sleep 120
done
say "PV example ROUTED; releasing copies to detail route"
for pass in 1 2 3 4 5 6; do
  for h in intel2 epyc8 epyc9 epyc10 epyc13 epyc14; do
    c="mkdir -p /srv/opentallas-scratch2/claude/KV-PV && touch /srv/opentallas-scratch2/claude/KV-PV/ROUTE_OK"
    if [ $h = intel2 ]; then bash -c "$c"; else ssh -o ConnectTimeout=60 $h "$c"; fi
  done
  sleep 1800
done

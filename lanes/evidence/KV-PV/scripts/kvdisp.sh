#!/bin/bash
# kvdisp.sh (hub unit kvpv-disp): start every held PV copy (synth..GRT, then wait) as memory allows: host with most free memory, not held, >= 90 GB
B=$HOME/tmp/kv-pv; P=$HOME/coord/lanes/posts/KV-PV.md
types=$(echo kv3_pv kv3_pve kv3_pv_v{1,12,1e,1n,2,2e,2n,2ne,3,3e,3n,3ne,4,4e,4n,4ne,5,5e,5n,5ne,6,6e,6n,6ne,7,7e,8,8e})
declare -A last
for t in $types; do
  while :; do
    grep -q "^$t " $B/launched.tsv 2>/dev/null && break
    best=; bm=89; now=$(date +%s)
    for h in epyc10 epyc14 epyc9 intel2 epyc13 epyc8; do
      grep -qE "^$h " $HOME/.config/ot-run/held_hosts 2>/dev/null && continue
      [ $((now - ${last[$h]:-0})) -lt 420 ] && continue
      m=$(if [ $h = intel2 ]; then free -g; else ssh -o ConnectTimeout=30 $h free -g; fi | awk '/Mem:/{print $7}')
      [ ${m:-0} -gt $bm ] && { bm=$m; best=$h; }
    done
    if [ -n "$best" ]; then
      bash $B/kvlaunch.sh $t $best >> $B/launch.log 2>&1 || echo "- $(date '+%F %H:%M %Z') WATCH [KV-PV] $t launch on $best FAILED (launch.log)" >> $P
      last[$best]=$(date +%s); break
    fi
    sleep 120
  done
  sleep 20
done
echo "- $(date '+%F %H:%M %Z') WATCH [KV-PV] all 30 copies started (synth..GRT): $B/launched.tsv" >> $P

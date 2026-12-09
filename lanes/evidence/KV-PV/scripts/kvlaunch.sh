#!/bin/bash
# kvlaunch.sh TYPE HOST (run on the hub): ship the prepared kit epyc14:tmp/kvpv/ready/TYPE to HOST and start pvc-TYPE + pvc-bf-TYPE there
t=$1; h=$2; W=/srv/opentallas-scratch2/claude/KV-PV; B=$HOME/tmp/kv-pv
run() { if [ $h = intel2 ]; then bash -c "$1"; else ssh -o ConnectTimeout=60 $h "$1"; fi; }
grep -qx "$t .*" $B/launched.tsv 2>/dev/null && { echo "$t already launched"; exit 0; }
run "mkdir -p $W/S14c $W/s14c" || exit 1
tar -C $B -cf - kvrun.sh kvbf.sh | run "tar -C $W -xf -"
ssh epyc14 "cd tmp/kvpv && tar -cf - S14c" | run "tar -C $W -xf -"
if [ $h = epyc14 ]; then ssh epyc14 "mkdir -p $W/s14c/$t && cp -a tmp/kvpv/ready/$t/. $W/s14c/$t/" || exit 1
else ssh epyc14 "cd tmp/kvpv/ready && tar -cf - $t" | run "tar -C $W/s14c -xf -" || exit 1; fi
run "test -f $W/s14c/$t/$t/config.mk && systemd-run --user --unit=pvc-$t --collect /usr/bin/bash -c 'bash $W/kvrun.sh $t $h > $W/s14c/$t/go.log 2>&1' && systemd-run --user --unit=pvc-bf-$t --collect /usr/bin/bash $W/kvbf.sh $t $h" || exit 1
echo "$t $h $(date +%F_%T)" >> $B/launched.tsv

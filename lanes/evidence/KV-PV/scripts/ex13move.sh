#!/bin/bash
# ex13move.sh (hub): move arm B (placed) from epyc9 to epyc13: copy, queue the replacement there, then stop my waiting epyc9 units
set -e
W=/srv/opentallas-scratch2/claude/KV-PV; B=$HOME/tmp/kv-pv
ssh epyc13 "mkdir -p $W/ex13b $W/S13 && systemd-run --user --unit=kvpv-hold-ex13b --collect /usr/bin/bash -c 'sleep 604800; :' $W/ex13b $W/S13"
ssh epyc9 "tar -C $W -cf - S13" | ssh epyc13 "tar -C $W -xf -"
ssh epyc9 "tar -C $W/ex13b -cf - run_kit.sh orfs_image flow_tag macro_place.plan.tcl macro_place.exA.tcl STATE kv3_pv_v12e" | ssh epyc13 "tar -C $W/ex13b -xf -"
scp -q $B/ex13run.sh epyc13:$W/ex13b_run.sh; scp -q $B/ex13b_bf.sh epyc13:$W/ex13b_bf.sh
ssh epyc13 "R=\$(ls -d $W/ex13b/kv3_pv_v12e/run/results/asap7/*/base); ls \$R/3_place.odb && rm -f $W/ex13b/kv3_pv_v12e/resume.json && systemd-run --user --unit=kvpv-ex13b --collect /usr/bin/bash -c 'bash $W/ex13b_run.sh ex13b epyc13 > $W/ex13b/go.log 2>&1' $W/ex13b && systemd-run --user --unit=kvpv-ex13b-bf --collect /usr/bin/bash $W/ex13b_bf.sh"
sleep 60
ssh epyc13 "systemctl --user is-active kvpv-ex13b" | grep -qx active || { echo "MOVE: new unit not active; epyc9 left as is"; exit 1; }
ssh epyc9 "systemctl --user stop kvpv-ex13b kvpv-ex13b-bf; echo moved-to-epyc13 > $W/ex13b/MOVED; for c in \$(docker ps --format '{{.Names}}'); do m=\$(docker inspect \$c --format '{{range .Mounts}}{{if eq .Destination \"/work\"}}{{.Source}}{{end}}{{end}}'); case \$m in $W/ex13b/*) echo STILL-RUNNING \$c \$m;; esac; done"
ssh epyc13 "tail -3 $W/ex13b/go.log | cut -c1-250"

#!/bin/bash
# bays13.sh (epyc13): stop only arm B's CTS container, add die bays + pad keepouts, rerun from PDN under unit kvpv-ex13c
set -e
W=/srv/opentallas-scratch2/claude/KV-PV; D=$W/ex13b; K=$D/kv3_pv_v12e; B=$(ls -d $K/run/results/asap7/*/base)
ls $B/2_3_floorplan_tapcell.odb >/dev/null
for c in $(docker ps --format '{{.Names}}'); do
  m=$(docker inspect $c --format '{{range .Mounts}}{{if eq .Destination "/work"}}{{.Source}}{{end}}{{end}}')
  [ "$m" = "$K" ] && ot-heavy-stop --match $c --who KV-PV --reason "rerun from PDN with die bays (owner rule)" 2>&1 | grep -v OT-KILL | tail -1
done
sleep 20
mkdir -p $D/nobays; mv $B/2_4_floorplan_pdn.odb $B/2_floorplan.odb $B/2_floorplan.sdc $B/3_* $B/4_* $D/nobays/ 2>/dev/null || true
bash $D/bayspad.sh $K
rm -f $K/resume.json $K/.kwrs_done.* $K/.resume_from; ls $K/FAIL* 2>/dev/null && mv $K/FAIL* $D/nobays/
# same chain without the side probe (the first probe still runs under kvpv-ex13b)
python3 - $W/ex13b_run.sh $W/ex13c_run.sh <<'PY'
import sys
s=open(sys.argv[1]).read(); a=s.index('  P=$D/probe3/$t'); b=s.index('  heavy $K 32 8 cts $runner')
open(sys.argv[2],'w').write(s[:a]+s[b:])
PY
sed 's/is-active -q kvpv-ex13b /is-active -q kvpv-ex13c /' $W/ex13b_bf.sh > $W/ex13c_bf.sh
systemd-run --user --unit=kvpv-ex13c --collect /usr/bin/bash -c "bash $W/ex13c_run.sh ex13b epyc13 > $D/go_bays.log 2>&1" $D
systemd-run --user --unit=kvpv-ex13c-bf --collect /usr/bin/bash $W/ex13c_bf.sh
systemctl --user stop kvpv-ex13b-bf
sleep 120
systemctl --user is-active kvpv-ex13c; grep -E "ot-run: ->|NOT.RUN|ot-heavy: (admitted|waiting)|FAIL" $D/go_bays.log | tail -3 | cut -c1-200
grep -E "POST_PDN_TCL|POST_DETAIL_ROUTE_TCL" $K/config.mk

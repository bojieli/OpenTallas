#!/bin/bash
# CLOSURE-DRC 12-19: full front half on any host: steps 0-2 here (sha check, restore wire types, GATE-5), then chain_c1r.sh (drc_truth, short scan, route_bind unless STOP_AFTER=4).
# usage: chain_c1f.sh UNIT FIXED_SHA256 BASE_SHA256 HOSTALIAS   (dir $B/$UNIT holds fixed.odb = the repaired db as its lane wrote it, base.odb = the counted db)
set -u
U=$1; FS=$2; BS=$3; H=$4
B=/srv/opentallas-scratch2/claude/CLOSURE-DRC/c1; D=$B/$U; S=$B/scripts
RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); DP=$RT/tools/die_plan
IMG=openroad/orfs:asap7lock-ot6; OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
L=$D/chain.log; exec >> $L 2>&1
echo "== $(date -u +%FT%TZ) $U chain C1 (full front half) on $H rt=$RT image=$IMG ($(docker image inspect -f '{{.Id}}' $IMG | cut -c8-19))"
st(){ printf '%s\t%s\t%s\t%s\n' "$U" "$1" "$2" "$(date -u +%FT%TZ)" >> $B/STATUS.tsv; }
a=$(sha256sum $D/fixed.odb | cut -c1-64); b=$(sha256sum $D/base.odb | cut -c1-64)
[ "$a" = "$FS" ] && [ "$b" = "$BS" ] || { echo "0 SHA MISMATCH fixed $a want $FS base $b want $BS"; st 0-sha FAIL; exit 1; }
echo "0 sha ok fixed ${a:0:12} base ${b:0:12}"; st 0-sha OK
dk(){ docker run --rm --network none --memory 64g -u $(id -u):$(id -g) -v $D:/f -v $DP:/dp:ro -v $S:/s:ro "$@"; }
dk -e OT_IN=/f/base.odb -e OT_TYPES=/f/base_types.txt $IMG $OR -no_init -exit /s/base_types.tcl > $D/types.log 2>&1
dk -e OT_IN=/f/fixed.odb -e OT_TYPES=/f/fixed_types.txt $IMG $OR -no_init -exit /s/base_types.tcl > $D/types_fixed.log 2>&1
echo "1 FIXED-typed nets: fixed db $(awk -F'\t' '$2=="64"' $D/fixed_types.txt | wc -l), counted base $(awk -F'\t' '$2=="64"' $D/base_types.txt | wc -l)"
dk -e OT_IN=/f/fixed.odb -e OT_OUT=/f/6_final.odb -e OT_TYPES=/f/base_types.txt $IMG $OR -no_init -exit /s/restore_types.tcl > $D/restore.log 2>&1
R1=$(grep -h OT_RESTORE $D/restore.log | tail -1); echo "1 $R1"
[ -s $D/6_final.odb ] || { echo "1 FAILED: no restored db"; st 1-restore "FAIL $R1"; exit 1; }
T=$(sha256sum $D/6_final.odb | cut -c1-64); echo "1 db under test $T"; st 1-restore "$R1 -> ${T:0:12}"
nc(){ dk $IMG $OR -python -no_init -exit /s/netcount.py /f/$1 2>/dev/null | grep NETCOUNT | cut -c10-; }
NB=$(nc base.odb); NO=$(nc 6_final.odb); echo "{\"base\": $NB, \"out\": $NO}" > $D/gate5.json
G=$(python3 -I -c "
import json; g=json.load(open('$D/gate5.json')); b,o=g['base'],g['out']
ok = o['signal_nets']==b['signal_nets'] and o['wired']>=b['wired'] and o['open']==0
print(('PASS' if ok else 'FAIL'), 'signal', b['signal_nets'], '->', o['signal_nets'], 'wired', b['wired'], '->', o['wired'], 'open', b['open'], '->', o['open'])")
echo "2 GATE-5 $G"; st 2-gate5 "$G"
case "$G" in PASS*) ;; *) echo "2 GATE-5 FAILED: stop"; exit 5;; esac
exec bash $S/chain_c1r.sh $U $T $BS $H

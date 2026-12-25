#!/bin/bash
# remote: arm_poll.sh ARM ROOT CLAIMED MODE HOST ; prints one table line or a NO-ODB line. Newest stage odb (floorplan or later) under ROOT; skips if already measured.
# REPAIR 12-11: key was built with tr ' ' _ only, so ARM names containing '/' or parentheses (PVG_A "(R0/R1 ...)") made
# out/arm_<key>.log an impossible path: ot-run never ran and every poll printed "measure failed". Key is now [A-Za-z0-9._-] only,
# and a failure prints the log tail. runone.sh dumps rows too (dump_macros_rows.py).
T=$(cd "$(dirname "$0")" && pwd); C=${CHAN_AUDIT_DIR:-/srv/opentallas-scratch2/claude/CHANNEL-AUDIT}
arm=$1; root=$2; cl=$3; mode=$4; host=$5
key=$(printf '%s' "$arm" | tr -c 'A-Za-z0-9._-' '_')
odb=$(find "$root" -type f \( -name '2_1_floorplan.odb' -o -name '2_floorplan.odb' -o -name '3_*place*.odb' -o -name '4_1_cts.odb' -o -name '5_1_grt.odb' -o -name '6_final.odb' \) -printf '%T@ %p\n' 2>/dev/null | grep -v failed | sort -n | tail -1 | cut -d' ' -f2-)
[ -n "$odb" ] || { echo "| $arm | $cl | no odb yet | - | - |"; exit 0; }
sig="$odb $(stat -c %Y:%s "$odb")"
if [ "$(cat $C/out/arm_$key.sig 2>/dev/null)" = "$sig" ]; then echo SAME; exit 0; fi
MEMG=24 ot-run --mem 24 --threads 1 --hosts $host --dir $C -- bash $C/runone.sh "$odb" arm_$key.json < /dev/null > $C/out/arm_$key.log 2>&1
[ -s $C/out/arm_$key.json ] || { echo "| $arm | $cl | measure failed ($(tail -c 160 $C/out/arm_$key.log 2>/dev/null | tr '\n|' '  ')) | - | $(basename $odb) |"; exit 0; }
echo "$sig" > $C/out/arm_$key.sig
python3 $C/arm_line.py "$arm" $C/out/arm_$key.json $cl $mode "$odb" "$root"

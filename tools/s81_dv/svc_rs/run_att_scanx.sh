#!/usr/bin/env bash
# OT_SVC_SCANX against the as-built scanner: run_att_scanx.sh DEFS-FILE ENGINE-LIB OUT [more options of both copies, e.g. load copies]
#   f = without the option, m = with it, ml = m with the rank one stage short (MUT 1), mq = m without the FIFO margin (MUT 2)
# Expected: SCX_CMP m=0 in every run; ml > 0 except nsel=1; mq stays 0 here, the fetch FIFO of the whole unit never fills enough:
# run_scanx_unit.sh shows MUT 2.
# nsel=1 and 2 end "FAIL" for landing coverage only (too few rows).  +selast=n puts the last SEL_IDS word n cycles before GO: SCX_EARLY shows
# fault bit 5 if the scan has not ended.
set -euo pipefail
R=$(cd "$(dirname "$0")/../../.." && pwd); G=$(cat "$1"); L=$2; O=$3; X=${4:-}; cd "$R"
TB=tb_svc_att_scanx ROWX=0 GDEFS="$G" J=${J:-12} BASE="OT_SVC_ATT_MEM_MACRO OT_SVC_ATT_LAND_SRAM OT_SVC_DIEPOS" OPTS="OT_SVC_ATT_RDPIPE OT_SVC_SCANX $X" \
  MUT1="OT_SVC_SCANX_MUT=1" MUT2="OT_SVC_SCANX_MUT=2" SEEDS="1" ENGLIB="$L" ARGS="+diepos=1" bash tools/s81_dv/svc_rs/run_att_timing_opts.sh "$O" || true
B=$O/obj/Vtb_svc_att_scanx; [ -x "$B" ] || { echo "NOT-BUILT"; exit 1; }
one() { l=$1; shift; "$B" +diepos=1 "$@" > "$O/$l.log" 2>&1 || true
        echo "$l $* | $(grep -hE '^SCX_CMP|^SCX_SEQ|^SCX_EARLY|^LAND_PROG_VERDICT|TIMEOUT|^FIRST' "$O/$l.log" | tr '\n' '~')"; }
F="+nsel=80 +ownm=2 +pc1=1 +lat=200 +gogap=2500"
for s in 1 2 3; do
  one def$s +seed=$s & one full$s +seed=$s $F & one gap$s +seed=$s $F +selgap=40 & one gapfast$s +seed=$s +nsel=80 +selgap=24 +gogap=600 &
  one n17_$s +seed=$s +nsel=17 +selgap=3 & one wrap$s +seed=$s +nsel=80 +wrst=0 +nop=14 +gogap=600 +selgap=20 &
done; wait
for n in 1 2 15 16 32 33 250; do one n$n +seed=4 +nsel=$n +gogap=1200 & done
one short +seed=1 +nsel=80 +shortgo=2 & one short2 +seed=1 +nsel=250 +shortgo=1 & wait
for n in 8 40 80 100 150; do one early80_$n +seed=1 +nsel=80 +selast=$n +nop=1 +gogap=600 & done; wait
for n in 8 80 150 300; do one early250_$n +seed=1 +nsel=250 +selast=$n +nop=1 +gogap=600 & done; wait
echo SCANX-END

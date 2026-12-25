#!/bin/bash
# S81-RTL-MAIN 12-25: how old do the Engram responses get behind the real channel controller (ot_s81_hbm_pcc: refresh, bank
# timing, in-order queue) and with reader requests queued on the same channels?  Core E in the signed form, wait 16, relay
# rows of the plan, 9 registers a hop of the tap chain, service age 4000 so that nothing is cut off.
#   bench_hbm_age.sh <work dir>     PH="0 62 124" lane to the PHY, ckh each way; QS="0 1 4 12" reader requests open a lane;
#                                   SS="1 2 3 4" seeds; NW=30 windows; P=8 runs at once
# One line a run: HBM_AGE <lane> <readers> <seed> max_response_age <edges>.  A measurement: rc 1 only if a run has no result or
# its responses are wrong.  Runs from the repo root.
set -u
export W=$(realpath -m ${1:?work}) NW=${NW:-30}; mkdir -p $W
X=""; for d in HXL XQ_OHSEL BF_PREDEC TMAP_CPRE MACRO_F6 RST_TIMED HXW_POS SYNC_RST STATE_TIES HXWAIT=16; do X="$X +define+OT_S81ENG_$d"; done
XDEF="$X +define+OT_ENG_TB_PCC" XG="-GLAYER=0 -GROW_IN0=1 -GROW_IN1=1 -GROW_RES=1 -GRETURN_AGE=4000 -GHXW=16 -GCS=8" \
    bash tools/s81_dv/eng_rr/bench_rr_split.sh $W/b base > $W/b.out 2>&1
[ -x $W/b/obj/sim ] || { tail -5 $W/b.out; echo "HBM_AGE FAIL build"; exit 1; }
one() {
    read -r p q s <<<"$1"; L=$W/$p.$q.$s.log
    $W/b/obj/sim +OT_ROM_DIR=$W/b/rom +PHYD=$p +RDQ=$q +SEED=$s +NW=$NW > $L 2>&1
    a=$(sed -n 's/^TB_ENG_RR_HBM channel queue max \([0-9]*\) longest read \([0-9]*\) ckh.* max_response_age \([0-9]*\) .*/max_response_age \3 channel_queue \1 longest_read_ckh \2/p' $L)
    grep -q '^TB_ENG_RR_LOCKSTEP .* mismatches 0$' $L && grep -q '^TB_ENG_RR_STATS .* errs win 0 ob 0 xq 0 rd 0 rung 0 flt 0$' $L && r=ok || r=BAD
    echo "HBM_AGE lane $p readers $q seed $s ${a:-no result} $r"
}
export -f one
for p in ${PH:-0 62 124}; do for q in ${QS:-0 1 4 12}; do for s in ${SS:-1 2 3 4}; do echo "$p $q $s"; done; done; done |
    xargs -P ${P:-8} -d '\n' -I{} bash -c 'one "$1"' _ {} | tee $W/summary.txt
! grep -q 'no result\|BAD' $W/summary.txt

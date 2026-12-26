#!/bin/bash
# S81-RTL-MAIN 12-25: E's wait for the hash result (HXWAIT) against relay rows and the hash layer, in lockstep with the monolith
# (bench_rr_split.sh).  All runs but the first two use the defines of the signed core E.
#   bench_hash_wait.sh <work dir> [case ...]      P=<parallel builds, default 4>    run from the repo root
# Each case states what must happen: pass, fail (the wait is one edge too short, or a deliberate error in the
# setting), or fault (a response after the service age, or a bad boot word: must be flagged before a wrong word leaves the core).
# Prints one line a case and HASH_WAIT PASS / FAIL.
set -u
W=$(realpath -m ${1:?work}); shift; mkdir -p $W; export W
S="+define+OT_S81ENG_HXL +define+OT_S81ENG_XQ_OHSEL +define+OT_S81ENG_BF_PREDEC +define+OT_S81ENG_TMAP_CPRE +define+OT_S81ENG_MACRO_F6"
export S="$S +define+OT_S81ENG_RST_TIMED +define+OT_S81ENG_HXW_POS +define+OT_S81ENG_SYNC_RST +define+OT_S81ENG_STATE_TIES"
# name | expected | signed defines | layer | wait | rows in0 in1 res | gap between windows (the lookup needs 1) | split variant | RETURN_AGE (default 1536) | compiled age, boot word and
# compiled wait of the split (with these the core has BOOT_CFG 1 and takes age and wait from the word, see BOOT_WORD in the bench)
CASES='main_l1|pass|0|1|12|0 0 0|400|base
main_l0|pass|0|0|12|0 0 0|400|base
now_l1|pass|1|1|12|0 0 0|400|base
now_l0|fail|1|0|12|0 0 0|400|base
now_l1_rows|fail|1|1|12|1 1 1|400|base
rows_l1_w13|fail|1|1|13|1 1 1|400|base
rows_l1_w14|pass|1|1|14|1 1 1|400|base
rows_l0_w14|fail|1|0|14|1 1 1|400|base
rows_l0_w15|pass|1|0|15|1 1 1|400|base
rows_l1_w16|pass|1|1|16|1 1 1|400|base
rows_l0_w16|pass|1|0|16|1 1 1|400|base
uneven_l0_w15|fail|1|0|15|2 1 1|400|base
uneven_l0_w16|pass|1|0|16|2 1 1|400|base
uneven_l1_w16|pass|1|1|16|2 1 1|400|base
rows_l0_w20|pass|1|0|20|1 1 1|400|base
minint_l1_w12|pass|1|1|12|0 0 0|1|base
minint_l1_w16|pass|1|1|16|1 1 1|1|base
minint_l0_w16|pass|1|0|16|1 1 1|1|base
tooclose_w12|fail|1|1|12|0 0 0|0|base
tooclose_w16|fail|1|1|16|1 1 1|0|base
age640_l1_w16|pass|1|1|16|1 1 1|400|base|640
age640_l0_w16|pass|1|0|16|1 1 1|400|base|640
flip_l1_w16|fail|1|1|16|1 1 1|400|sm1
late_in|pass|1|1|16|1 1 1|400|base|492
late_out|fault|1|1|16|1 1 1|400|base|491
late_next|fault|1|1|16|1 1 1|1|base|420
boot_late_in|pass|1|1|16|1 1 1|400|base|497|1536|1|16
boot_late_out|fault|1|1|16|1 1 1|400|base|496|1536|1|16
boot_late_next|fault|1|1|16|1 1 1|1|base|420|1536|1|16
boot_long|pass|1|1|16|1 1 1|1|base|9000|1536|1|16
boot_none|pass|1|0|16|1 1 1|1|base|4096|4096|0|16
boot_south|pass|1|0|15|1 1 1|1|base|2500|1536|1|12
boot_north|pass|1|1|20|1 1 1|1|base|700|1536|2|16
boot_south_l0_w14|fail|1|0|14|1 1 1|400|base|1200|1536|1|16
boot_wrongunit|fail|1|1|20|1 1 1|400|base|1200|1536|3|16
boot_fragment|fail|1|1|20|1 1 1|400|base|1200|1536|4|16
boot_noflag|fail|1|1|20|1 1 1|400|base|1200|1536|5|16
boot_range|fault|1|1|16|1 1 1|400|base|1536|1536|6|16'
one() {
    IFS='|' read -r n want sg l w rows gap v ra sa aw sw <<<"$1"; read -r a b c <<<"$rows"
    x="+define+OT_S81ENG_HXWAIT=${sw:-$w}"; [ $sg = 1 ] && x="$x $S"; [ -n "$sa" ] && x="$x +define+OT_S81ENG_BOOT_CFG"
    rm -f $W/$n/run.log
    J=${J:-6} XDEF="$x" XG="-GLAYER=$l -GROW_IN0=$a -GROW_IN1=$b -GROW_RES=$c -GGAP=$gap -GRETURN_AGE=${ra:-1536} -GSPLIT_AGE=${sa:-${ra:-1536}} -GBOOT_WORD=${aw:-0} -GHXW=$w" \
        bash tools/s81_dv/eng_rr/bench_rr_split.sh $W/$n $v > $W/$n.out 2>&1
    got=none; grep -q 'ENG_RR_SPLIT PASS' $W/$n.out && got=pass
    # a run that did not reach its verdict (build error, crash) is no failure of the design
    grep -q '^TB_ENG_RR_LOCKSTEP_CFG ' $W/$n/run.log && grep -q "ENG_RR_SPLIT FAIL $v" $W/$n.out && got=fail
    # fault = failed, the split's sticky fault is set (st[1] late or missing response, st[0] boot word), and no wrong word or row
    # left the core before it
    [ $want = fault ] && [ $got = fail ] && grep -qE '^TB_ENG_RR_LOCKSTEP_CFG .* split_st (..1.|...1) unflagged_rung 0 unflagged_rows 0$' $W/$n/run.log && got=fault
    [ $got = $want ] && r=OK || r=WRONG
    echo "$r $n expected $want got $got: $(grep -hE "^TB_ENG_RR_LOCKSTEP_(CFG|DATES) " $W/$n/run.log | cut -d" " -f2- | paste -sd" ")"
    find $W/$n/obj -delete 2>/dev/null
}
export -f one
SEL=$CASES; [ $# -gt 0 ] && SEL=$(for c in "$@"; do grep "^$c|" <<<"$CASES" || echo "$c|unknown"; done)
printf '%s\n' "$SEL" | xargs -P ${P:-4} -d '\n' -I{} bash -c 'one "$1"' _ {} | tee $W/summary.txt
n=$(wc -l <<<"$SEL")
if [ "$(grep -c '^OK ' $W/summary.txt)" = "$n" ]; then echo "HASH_WAIT PASS $n cases"; exit 0; fi
echo "HASH_WAIT FAIL"; exit 1

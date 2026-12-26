#!/bin/bash
# frame_seam_bench.sh <outroot> [M=h9|h10] (cwd = repo root; run on the FLEET via ot-run, ~6 GB / ~12 min per build):
# S81-P7 10-23 -- FRAMED-TRAFFIC seam bench for the banded frame with plan-width seams (vgcs twin,
# rtl/dsrom_sys/s81_dv/frame_lp/vgcs/col_<M>_l4_lp_rf3r.sv).  The per-element frame bench (SET=each) and the random-x
# lockstep (tb_col_*_l4_lp) are blind to seam timing (S81-P6 13:32): +1 edge on the 536-b seams, a seam-wide 1-edge-early
# seam and the landing mutants all PASS there.  This bench drives the frame as the die does: SET=plan (all 12 q elements
# in one K-split phase, x streamed per beat, rows placed by the frame return legaliser on the source-pinned landed
# schedule results/arch/s81_dv_1016/frame_l4_cluster/compiler/col_<M>_schedule.json), and requires every ret word to equal
# the compiler's calendar (edge, tag, value) exactly plus every xo word.  Mutants (each must FAIL):
#   late<N>  : one 536-b band seam (x chain) re-timed +1 edge (u_lpl_<N>_r K 2 -> 3); h9 N = 9, 13; h10 N = 17, 32
#   short    : every seam 1 edge early (ot_pl_seam_r without its flop-last register; SEAM_SV mutant)
#   unland   : LP_MUT 1, the r1->r0 return seam bypassed (twin MUT == 1)
#   landread : LP_MUT 2, the r1->r0 return seam +1 edge (twin MUT == 2)
#   reset    : LP_MUT 4, one reset-forest leaf 400 edges late (twin MUT == 4)
# TWIN = the frame RTL under test (default the vgcs twin; the plan contents bench twin: frame_band_plan.py --bench-top).
# SEAM_REF (always on): tools/s81_dv/frame_seam_ref.py adds the vgch reference twin and compares every seam output every
# edge from SEAM_T0 (default 0) -- the ret calendar alone missed the x-seam mutants (x lands with slack before go).
# Env: XO_LAT (x -> xo edges, default 1; 2 = plan contents with the R3-INTERNAL x chain), MUTS (default: base + all), LK (lane strap, default 2; LDLY passes to frame_bench.sh), J (build jobs), PAR (parallel builds, default 1), BFVEC (BF phase vector dir: also run, and check its return calendar with xs_place.py check, fixtures BF_FIXTURES,
# the BF framed traffic on each build -- required to exercise the 536-b x2 payload seams).  Exit 0 = base PASS and every mutant FAIL.
# S81-FRAME-FIX-1 11-11 (late<N> blind without BFVEC): the late seams (h9 9/13, h10 17/32) are the 536-b x2 payload seams;
# the q-only plan set never drives them (SEAM_ACT lpl_<N> toggles 0), so a late<N> run without BFVEC re-times an idle bus
# and PASSes by construction (the 11-11 seam_h9 'late9 PASS' run had no BFVEC).  late<N> now refuses to run without
# BFVEC (NOT_EXERCISED, a bench failure), and every late<N> line reports the mutated seam's toggles in the plan and BF
# runs (late_seam_toggles=plan:<a>,bf:<b>); a late<N> verdict with 0 toggles in both is NOT_EXERCISED, never a catch.
# A BF vector on the LP calendar of the bench's lane strap: OT_XS_BF_FRAME=lp xs_place.py gen --frame <die frame of
# this master at E = LK> --op attn.wo_a --nth 0 (col_h9 E2: u_f_0L03; col_h10 E2: u_f_0L01).
# FRAME_SCHED (passed to frame_bench.sh): the landed schedule of the twin under test (e.g. a pin-cycle twin's own extracted
# schedule); default the committed one.
set -u
# frame_bench.sh builds the frame alone with this one RTL define of the die list; the compiler must date the same build
. "$(dirname "$0")/selected_defines.sh"; ot_s81_use_defines DSFD_PQ_STATIC_X2 "the frame_bench.sh build" || exit 2
O=$1; M=${2:-h9}; MASTER=col_$M; mkdir -p $O
TW=${TWIN:-rtl/dsrom_sys/s81_dv/frame_lp/vgcs/${MASTER}_l4_lp_rf3r.sv}
case $M in h9) LATE="9 13";; h10) LATE="17 32";; *) echo "unknown M=$M"; exit 3;; esac
ALL="base"; for n in $LATE; do ALL="$ALL late$n"; done; ALL="$ALL short unland landread reset"
MUTS=${MUTS:-$ALL}
run_one() {   # $1 = mutant name
  local mu=$1 od=$O/$1 lmut=0 lpsv=$TW seam=rtl/common/landed_parent/ot_pl_seam.sv
  mkdir -p $od
  case $mu in
    base) ;;
    late*) n=${mu#late}; lpsv=$od/${MASTER}_l4_lp_rf3r.sv
           [ -n "${BFVEC:-}" ] || { echo "SEAM_BENCH $M $mu: NOT_EXERCISED seam lpl_$n is a BF x2 payload seam, idle in the q plan set: BFVEC required"; return 3; }
           sed -E "/ u_lpl_${n}_r /s/\.K\(2\)/.K(3)/" $TW > $lpsv
           [ $(diff $TW $lpsv | grep -c '^>') = 1 ] || { echo "$mu: MUTANT_EMIT_FAILED"; return 3; } ;;
    short) seam=$od/ot_pl_seam_short.sv
           python3 - rtl/common/landed_parent/ot_pl_seam.sv $seam <<'PY' || { echo "$mu: MUTANT_EMIT_FAILED"; return 3; }
import re, sys
s = open(sys.argv[1]).read(); n = 0
for mod, early in (('ot_pl_seam_r', 'pad[CK-2]'), ('ot_pl_seam_r_pl', 'pk')):
    m = re.search(r'module %s #.*?endmodule' % mod, s, re.S)
    if not m: continue
    b = m.group(0).replace("assign o[c*CHUNK_BITS +: CW] = oq;", "assign o[c*CHUNK_BITS +: CW] = warm ? %s : {CW{1'b0}};" % early)
    n += b != m.group(0); s = s[:m.start()] + b + s[m.end():]
# S81-P9-RTL: the relay-placeable reader (flop-last = station u_y_q): bypass the station, gate p_K with its warm flags
m = re.search(r'module ot_pl_seam_r_plq #.*?endmodule', s, re.S)
if m:
    b = m.group(0).replace("ot_pl_seam_cq #(.W(W), .CHUNK_BITS(CHUNK_BITS)) u_y_q (.ck(ck), .clr_n(wq), .d(pk), .q(o));",
        "for (genvar c2 = 0; c2 < CHUNKS; c2 = c2 + 1) begin : g_short\n"
        "        localparam integer CW2 = (W - c2*CHUNK_BITS < CHUNK_BITS) ? W - c2*CHUNK_BITS : CHUNK_BITS;\n"
        "        assign o[c2*CHUNK_BITS +: CW2] = g_chunk[c2].warm ? pk[c2*CHUNK_BITS +: CW2] : {CW2{1'b0}};\n    end")
    n += b != m.group(0); s = s[:m.start()] + b + s[m.end():]
assert n >= 1; open(sys.argv[2], 'w').write(s)
PY
           ;;
    unland|landread|reset) lmut=$mu ;;
    *) echo "unknown mutant $mu"; return 3 ;;
  esac
  # seam observer (SEAM_REF): the vgch reference twin on the same traffic, every seam output compared every edge
  python3 tools/s81_dv/frame_seam_ref.py --master $MASTER --dut $lpsv --ref rtl/dsrom_sys/s81_dv/frame_lp/vgch/${MASTER}_l4_lp_rf3r.sv \
    --out-ref $od/ref_twin.sv --out-svh $od/seam_ref.svh --t0 ${SEAM_T0:-0} > $od/seam_ref.log 2>&1 || { echo "$mu: SEAM_REF_FAILED"; return 3; }
  # XO_LAT (S81-P9-RTL): the twin's x -> xo latency (2 for the plan contents with the R3-INTERNAL x-forward chain)
  FRAME_LP=1 SET=plan FRAME_LP_SV=$lpsv SEAM_SV=$seam LK=${LK:-2} VFLAGS="-DSEAM_REF -DTB_XO_LAT=${XO_LAT:-1} +incdir+$od $od/ref_twin.sv" \
    bash tools/s81_dv/frame_bench.sh $od $MASTER $lmut > $od/frame_bench.log 2>&1
  local line; line=$(grep -m1 '^FRAME_SET' $od/frame_bench.log)
  local chk; chk=$(grep -h -m2 -E 'PLAN_MISMATCH|MISMATCH|FAULT|COVERAGE|BAD_' $od/check_plan.log 2>/dev/null | head -2 | cut -c1-200 | tr '\n' ' ')
  local nsm; nsm=$(grep -c 'SEAM_MISMATCH' $od/run_plan.log 2>/dev/null); chk="seam_mismatch_lines=${nsm:-0} $chk"
  # BF framed traffic (BFVEC: an xs_place.py gen BF phase vector dir, e.g. attn.wo_a phase 65 of this master's frame): the
  # 536-b x2 payload seams (h9 9/13, h10 17/32) only carry data in BF phases -- the q-only plan set leaves them at 0
  # toggles (SEAM_ACT).  Same build; caught = seam mismatches or a frame FAULT (the BF programme check faults on a late word)
  local bf=""
  if [ -n "${BFVEC:-}" ] && [ -x $od/obj/Vtb_s81dv_frame ]; then
    rm -rf $od/bfvec; cp -r $BFVEC $od/bfvec
    $od/obj/Vtb_s81dv_frame $(sed "s#+OT_ROM_DIR=[^ ]*#+OT_ROM_DIR=$(realpath $od/bfvec)#" $BFVEC/ARGS) > $od/run_bf.log 2>&1
    local bsm bft bact; bsm=$(grep -c 'SEAM_MISMATCH' $od/run_bf.log); bft=$(grep -m1 '^END' $od/run_bf.log | sed -E 's/.* fault=([0-9]+).*/\1/')
    bact=$(grep -E 'SEAM_ACT' $od/run_bf.log | awk '$4 > 0' | wc -l)
    # S81-P8 10-23: the BF return calendar check (xs_place.py check: every ret word = the compiler's (edge, tag, value))
    local bck; python3 tools/s81_dv/layer_prog/xs_place.py check --dir $od/bfvec --log $od/run_bf.log ${BF_FIXTURES:+--fixtures $BF_FIXTURES} > $od/check_bf.log 2>&1 && bck=PASS || bck=FAIL
    bf="bf_seam_mismatch_lines=$bsm bf_fault=${bft:-NA} bf_active_seams=$bact bf_calendar=$bck"
  fi
  # late<N>: the mutated seam must carry data in this run, else the verdict says nothing about its timing
  case $mu in late*) local n=${mu#late} tp tb
    tp=$(grep -m1 "^SEAM_ACT lpl_$n toggles" $od/run_plan.log 2>/dev/null | awk '{print $4}')
    tb=$(grep -m1 "^SEAM_ACT lpl_$n toggles" $od/run_bf.log 2>/dev/null | awk '{print $4}')
    bf="$bf late_seam_toggles=plan:${tp:-NA},bf:${tb:-NA}"
    [ "${tp:-0}" -gt 0 ] 2>/dev/null || [ "${tb:-0}" -gt 0 ] 2>/dev/null || bf="$bf NOT_EXERCISED" ;;
  esac
  echo "SEAM_BENCH $M $mu: ${line:-NO_RESULT $(tail -n 2 $od/frame_bench.log | tr '\n' ' ')} ${chk} ${bf}"
}
export -f run_one 2>/dev/null
for mu in $MUTS; do
  if [ "${PAR:-1}" -gt 1 ]; then run_one $mu > $O/$mu.res & while [ $(jobs -rp | wc -l) -ge ${PAR} ]; do wait -n; done
  else run_one $mu > $O/$mu.res; fi
done
wait
rc=0
for mu in $MUTS; do
  r=$(cat $O/$mu.res); echo "$r"
  if [ $mu = base ]; then echo "$r" | grep -q 'pass=1 fail=0 seam_mismatch_lines=0' || rc=1
    [ -z "${BFVEC:-}" ] || echo "$r" | grep -q 'bf_seam_mismatch_lines=0 bf_fault=0 bf_active_seams=[0-9]* bf_calendar=PASS' || rc=1
  else echo "$r" | grep -qE 'fail=1|bf_seam_mismatch_lines=[1-9]|bf_fault=[1-9]' || rc=1
    echo "$r" | grep -q 'NOT_EXERCISED' && rc=1; fi
done
echo "SEAM_BENCH_EXIT $M $rc"; exit $rc

#!/usr/bin/env bash
# OT_SVC_PVQ_WR (register stages in front of the P.V buffer) in the wrapper bench tb_svc_att_pvq_lock: dsdv_svc_att as built (f) against
# the option (m) and the option with a negative control (mm), every output every cycle.  Per stage count N of $STAGES:
#   legal    beat 0 written at the latest legal offset in 1 job of 4 (N cycles earlier than as built): m equals f, no fault
#   random   resets at any time, jobs too early, beats too late: m may only send a wrong P.V word with fault 15 or 19 set
#   late     every job N - 1 cycles before the as-built limit, one too few: m must raise fault 19, and every wrong word has it
#   cut      legal and late once more with a reset of 9 cycles that ends every second job inside its drain
#   owner    the owner of the P.V output changes inside a drain and back (no programme does this): no wrong word without a fault
# Controls: 1 one group writes the wrong row, 3 one group is never written (both must differ in legal traffic), 2 every write one
# more cycle late (fault 19 in legal traffic).  Run from the repo root: run_att_pvq_wr.sh WORKDIR.  Env: STAGES, SEEDS, NJOB, EXTRA
# (defines for all three forms),
# HEAD=1: m and mm also have OT_SVC_PVQ_HEAD (head word as a register); control 4 = its bench mutant (a write into the head is not taken).
# near = legal traffic with 5 cycles between the beats: every beat is written in the cycle in which its row becomes the head.
set -euo pipefail
O=$(realpath -m "$1"); STAGES=${STAGES:-"1 2 3 4"}; SEEDS=${SEEDS:-"1 2 3"}; NJOB=${NJOB:-200}; EXTRA=${EXTRA:-}; HEAD=${HEAD:-0}
HD=; MUTS="1 2 3"; if [ "$HEAD" = 1 ]; then HD=OT_SVC_PVQ_HEAD; MUTS="1 2 3 4"; fi
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
R=rtl/dsrom_sys/s81_dv/svc_rs; A=$R/dsdv_svc_att.sv; M=physical/asap7_memory_macros_v2
mkdir -p "$O"
python3 -I - "$O" <<'PY'
import sys
from pathlib import Path
b=Path(sys.argv[1]);s=Path('rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv').read_text();i=s.index('module ot_s81_svc_rt2_load_calendar')
(b/'calendar.sv').write_text(s[i:s.index('endmodule',i)+9]+'\n')
PY
mk() { local w=$1 s=$2; shift 2; local f="$w/dsdv_svc_att_$s.sv"
  { for d in "$@"; do echo "\`define ${d/=/ }"; done
    sed -E "s/^module dsdv_svc_att #\(/module dsdv_svc_att_$s #(/" "$A" | if [ "$s" = f ]; then cat; else awk '/^module dsdv_pv_source_identity/{x=1} !x{print}'; fi
    for d in "$@"; do echo "\`undef ${d%%=*}"; done; } > "$f"
  grep -q "^module dsdv_svc_att_$s " "$f" || { echo "rename failed $s"; exit 1; }; }
RC=0; bad() { echo "FAIL $*"; RC=1; }
# refused at compile time: a stage count outside 1 .. 4, and the option together with the macro form
for d in OT_SVC_PVQ_WR=5 OT_SVC_PVQ_WR=0 "OT_SVC_PVQ_WR=2 OT_SVC_PVQ_MACRO" OT_SVC_PVQ_WR=4; do
  W="$O/refuse"; mkdir -p "$W"
  for x in f m mm; do mk "$W" $x OT_SVC_ATT_MEM_MACRO $d; done
  r=0; "$VL" --lint-only --timing --top-module tb_svc_att_pvq_lock -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN \
    -DOT_SVC_MERGE_H4 -DOT_ATTN_HCORE -DOT_SVC_H8_REUSE_RT2 -DOT_SVC_NATIVE_RT2_CALENDAR \
    "$W/dsdv_svc_att_f.sv" "$W/dsdv_svc_att_m.sv" "$W/dsdv_svc_att_mm.sv" $R/dsdv_svc_mem_ar.sv $R/dsdv_svc_mem_la.sv $R/dsdv_svc_mem_lr.sv \
    $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v \
    rtl/hdc/v41x/ot_hdc_v41x_kreg.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv "$O/calendar.sv" $R/tb_svc_att_pvq_lock.sv > "$W/lint.log" 2>&1 || r=1
  if [ "$d" = OT_SVC_PVQ_WR=4 ]; then [ $r = 0 ] || { grep Error "$W/lint.log" | head; bad "$d does not compile"; }
  else grep -qE "Error.*OT_SVC_PVQ_WR_(must_be_1_to_4|excludes_OT_SVC_PVQ_MACRO)" "$W/lint.log" && echo "refused: $d" || bad "$d is not refused"; fi
done
val() { sed -nE "s/^$2 .*\\b$3=([0-9]+).*/\\1/p" "$1" | head -1; }
for n in $STAGES; do for mode in 1 2; do for mut in $MUTS; do
  [ "$mode" = 2 ] || [ "$mut" = 1 ] || continue
  W="$O/n${n}_mode${mode}_mut$mut"; mkdir -p "$W"
  mk "$W" f OT_SVC_ATT_MEM_MACRO $EXTRA
  mk "$W" m OT_SVC_ATT_MEM_MACRO $EXTRA $HD OT_SVC_PVQ_WR=$n
  mk "$W" mm OT_SVC_ATT_MEM_MACRO $EXTRA $HD OT_SVC_PVQ_WR=$n $([ $mut = 4 ] && echo OT_SVC_PVQ_HEAD_MUT || echo OT_SVC_PVQ_WR_MUT=$mut)
  "$VL" --binary --timing --top-module tb_svc_att_pvq_lock -Mdir "$W/obj" -j 8 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN \
    -DOT_SVC_MERGE_H4 -DOT_ATTN_HCORE -DOT_SVC_H8_REUSE_RT2 -DOT_SVC_NATIVE_RT2_CALENDAR -DOT_SVC_MEM_COV -GNJOB=$NJOB -GMODE=$mode \
    "$W/dsdv_svc_att_f.sv" "$W/dsdv_svc_att_m.sv" "$W/dsdv_svc_att_mm.sv" $R/dsdv_svc_mem_ar.sv $R/dsdv_svc_mem_la.sv $R/dsdv_svc_mem_lr.sv \
    $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v \
    rtl/hdc/v41x/ot_hdc_v41x_kreg.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv "$O/calendar.sv" $R/tb_svc_att_pvq_lock.sv > "$W/build.log" 2>&1 \
    || { tail -30 "$W/build.log"; echo "FAIL build n=$n mode=$mode mut=$mut"; exit 1; }
  for s in $SEEDS; do
    "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvohi=$((1022 - n)) > "$W/legal_s$s.log" 2>&1 &
    if [ "$mode" = 2 ]; then "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvolo=$((1022 - n)) +pvohi=$((1022 - n)) +pvstr=5 > "$W/near_s$s.log" 2>&1 & fi
    if [ "$mode$mut" = 21 ]; then "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvolo=$((1023 - n)) +pvohi=$((1023 - n)) +strmax=1 > "$W/late_s$s.log" 2>&1 &
      "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvohi=$((1022 - n)) +rstn=9 +midrst=1 > "$W/cutlegal_s$s.log" 2>&1 &
      "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvolo=$((1023 - n)) +pvohi=$((1023 - n)) +strmax=1 +rstn=9 +midrst=1 > "$W/cutlate_s$s.log" 2>&1 &
      "$W/obj/Vtb_svc_att_pvq_lock" +seed=$s +pvohi=$((1022 - n)) +flip=1 > "$W/owner_s$s.log" 2>&1 & fi
  done; wait
  for s in $SEEDS; do
    L="$W/legal_s$s.log"; t="n=$n mode=$mode mut=$mut seed=$s"
    grep -q "^PVQ_LOCK seed" "$L" || { bad "$t: no result"; continue; }
    w=$(val "$L" PVQ_LOCK_PV wrong_words_m); q=$(val "$L" PVQ_LOCK_PV of_them_without_fault_m); wm=$(val "$L" PVQ_LOCK_PV wrong_words_mm); f19=$(val "$L" PVQ_LOCK_PV fault19_cycles_mm)
    if [ "$mode" = 2 ]; then
      fc=$(val "$L" PVQ_LOCK fault_cycles); dn=$(val "$L" PVQ_LOCK done_cycles); to=$(val "$L" PVQ_LOCK done_timeouts)
      echo "legal  $t: $(grep -E '^(PASS|FAIL) macro' "$L" | sed 's/macro form/option/') as_built_fault_cycles=$fc done=$dn control: wrong_words=$wm fault19_cycles=$f19"
      grep -q "^PASS macro" "$L" && [ "$fc" = 0 ] && [ "$to" = 0 ] && [ "$dn" -ge $((NJOB / 2)) ] || bad "$t: the option differs in legal traffic, or the traffic is not legal"
      if [ "$mut" = 2 ]; then [ "$f19" -gt 0 ] || bad "$t: control 2 raises no fault 19"; else [ "$wm" -gt 0 ] || bad "$t: control $mut not caught"; fi
    else
      echo "random $t: wrong_words=$w without_fault=$q fault19_cycles=$(val "$L" PVQ_LOCK_PV fault19_cycles_m) fault15_cycles=$(val "$L" PVQ_LOCK_PV fault15_cycles_m) warm_resets=$(val "$L" PVQ_LOCK warm_resets) control: wrong_words=$wm"
      [ "$q" = 0 ] || bad "$t: $q wrong P.V words without fault 15 / 19"
    fi
    if [ "$mode" = 2 ]; then
      L="$W/near_s$s.log"; fc=$(val "$L" PVQ_LOCK fault_cycles); dn=$(val "$L" PVQ_LOCK done_cycles)
      ca=$(sed -nE 's/^PVH_COV .*\.u_m\..* write_at_advance=([0-9]+) .*/\1/p' "$L" | head -1); cb=$(sed -nE 's/^PVH_COV .*\.u_m\..* reads_wrong=([0-9]+).*/\1/p' "$L" | head -1)
      echo "near   $t: $(grep -E '^(PASS|FAIL) macro' "$L" | sed 's/macro form/option/') as_built_fault_cycles=$fc done=$dn write_at_advance=${ca:--} head_reads_wrong=${cb:--} control: wrong_words=$(val "$L" PVQ_LOCK_PV wrong_words_mm)"
      grep -q "^PASS macro" "$L" && [ "$fc" = 0 ] && [ "$dn" -ge $((NJOB / 2)) ] || bad "$t: the option differs when a beat arrives just before its slot"
      if [ "$HEAD" = 1 ]; then [ "${ca:-0}" -gt 0 ] && [ "${cb:-1}" = 0 ] || bad "$t: no write at an advance, or a wrong head word"; fi
    fi
    if [ "$mode$mut" = 21 ]; then
      L="$W/late_s$s.log"; w=$(val "$L" PVQ_LOCK_PV wrong_words_m); q=$(val "$L" PVQ_LOCK_PV of_them_without_fault_m); f=$(val "$L" PVQ_LOCK_PV fault19_cycles_m)
      echo "late   $t: wrong_words=$w without_fault=$q fault19_cycles=$f as_built_fault_cycles=$(val "$L" PVQ_LOCK fault_cycles)"
      [ "$(val "$L" PVQ_LOCK fault_cycles)" = 0 ] && [ "$f" -gt 0 ] && [ "$q" = 0 ] || bad "$t: a beat one cycle too late is not reported as fault 19"
      L="$W/cutlegal_s$s.log"; nc=$(val "$L" PVQ_LOCK_CUT jobs_cut_by_reset)
      echo "cut    $t: $(grep -E '^(PASS|FAIL) macro' "$L" | sed 's/macro form/option/') as_built_fault_cycles=$(val "$L" PVQ_LOCK fault_cycles) jobs_cut=$nc"
      grep -q "^PASS macro" "$L" && [ "$(val "$L" PVQ_LOCK fault_cycles)" = 0 ] && [ "$nc" -gt 0 ] || bad "$t: the option differs after a reset inside a drain"
      L="$W/cutlate_s$s.log"; w=$(val "$L" PVQ_LOCK_PV wrong_words_m); q=$(val "$L" PVQ_LOCK_PV of_them_without_fault_m); f=$(val "$L" PVQ_LOCK_PV fault19_cycles_m)
      echo "cutlate $t: wrong_words=$w without_fault=$q fault19_cycles=$f as_built_fault_cycles=$(val "$L" PVQ_LOCK fault_cycles)"
      [ "$f" -gt 0 ] && [ "$w" -gt 0 ] && [ "$q" = 0 ] && [ "$(val "$L" PVQ_LOCK fault_cycles)" = 0 ] || bad "$t: a late beat after a reset inside a drain is not reported"
      L="$W/owner_s$s.log"; w=$(val "$L" PVQ_LOCK_PV wrong_words_m); q=$(val "$L" PVQ_LOCK_PV of_them_without_fault_m); nf=$(val "$L" PVQ_LOCK_CUT owner_changes_while_sending)
      echo "owner  $t: changes_while_sending=$nf wrong_words=$w without_fault=$q fault19_cycles=$(val "$L" PVQ_LOCK_PV fault19_cycles_m) as_built_fault_cycles=$(val "$L" PVQ_LOCK fault_cycles)"
      [ "$nf" -gt 0 ] && [ "$q" = 0 ] || bad "$t: a wrong word without a fault when the owner changes"
    fi
  done
done; done; done
[ $RC = 0 ] && echo "PVQ_WR VERDICT PASS (head register $HEAD, stages $STAGES, seeds $SEEDS, $NJOB jobs)" || echo "PVQ_WR VERDICT FAIL"
exit $RC

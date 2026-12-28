#!/usr/bin/env bash
# SVC-LO-PVQ wrapper lock-step WITH the P.V buffer used (tb_svc_att_pvq_lock): flop form f, +OT_SVC_PVQ_MACRO form m (must equal f every
# cycle), +mutant mm (must differ).  Run from the repo root: run_att_pvq_lock.sh WORKDIR.  Env: SEEDS, NJOB, MODE (0 fixed, 1 random),
# MIN_COV (default 1000: writes and ptr_moves of u_m.u_pvq_mem in EVERY seed; the bypass counter is printed, not judged), MUT (default OT_SVC_PVQ_MACRO_MUT).
# FORM=sel: form m is OT_SVC_PVQ_SEL_COPY (decoded select copies, flops) and MUT one of its controls _MUT1 .. _MUT3; the coverage is then
# PVQ_LOCK_COV (fault-free: writes, back-to-back, full, write in a drain, write at a pointer move each >= MIN_SEL).  ARGS = extra plusargs.
set -euo pipefail
FORM=${FORM:-macro}; ARGS=${ARGS:-}; MIN_SEL=${MIN_SEL:-20}
if [ "$FORM" = sel ]; then MUT=${MUT:-OT_SVC_PVQ_SEL_COPY_MUT1}; MDEFS=${MDEFS:-OT_SVC_ATT_MEM_MACRO OT_SVC_PVQ_SEL_COPY}; MMDEFS=${MMDEFS:-OT_SVC_ATT_MEM_MACRO OT_SVC_PVQ_SEL_COPY $MUT}; fi
O=$(realpath -m "$1"); SEEDS=${SEEDS:-"1 2 3 4"}; NJOB=${NJOB:-400}; MODE=${MODE:-1}; MIN_COV=${MIN_COV:-1000}; MUT=${MUT:-OT_SVC_PVQ_MACRO_MUT}
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
mkdir -p "$O/src"
A=rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv
mk() { local s=$1; shift; local f="$O/src/dsdv_svc_att_$s.sv"
  { for d in "$@"; do echo "\`define $d"; done
    sed -E "s/^module dsdv_svc_att #\(/module dsdv_svc_att_$s #(/" "$A"
    for d in "$@"; do echo "\`undef $d"; done; } > "$f"
  grep -q "^module dsdv_svc_att_$s " "$f" || { echo "rename failed $s"; exit 1; }; }
mk f ${FDEFS:-OT_SVC_ATT_MEM_MACRO}
mk m ${MDEFS:-OT_SVC_ATT_MEM_MACRO OT_SVC_PVQ_MACRO}
mk mm ${MMDEFS:-OT_SVC_ATT_MEM_MACRO OT_SVC_PVQ_MACRO $MUT}
python3 -I - "$O" <<'PY'
import sys
from pathlib import Path
b=Path(sys.argv[1]);s=Path('rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv').read_text();i=s.index('module ot_s81_svc_rt2_load_calendar')
(b/'calendar.sv').write_text(s[i:s.index('endmodule',i)+9]+'\n')
PY
M=physical/asap7_memory_macros_v2; D=rtl/dsrom_sys/s81_dv/svc_rs
"$VL" --binary --timing --top-module tb_svc_att_pvq_lock -Mdir "$O/obj" -j 8 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN \
  -DOT_SVC_MERGE_H4 -DOT_ATTN_HCORE -DOT_SVC_H8_REUSE_RT2 -DOT_SVC_NATIVE_RT2_CALENDAR -DOT_SVC_MEM_COV -GNJOB=$NJOB -GMODE=$MODE \
  "$O/src/dsdv_svc_att_f.sv" "$O/src/dsdv_svc_att_m.sv" "$O/src/dsdv_svc_att_mm.sv" rtl/hdc/v41x/ot_hdc_v41x_kreg.sv $D/dsdv_svc_mem_ar.sv $D/dsdv_svc_mem_la.sv $D/dsdv_svc_mem_lr.sv \
  $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v \
  rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv "$O/calendar.sv" $D/tb_svc_att_pvq_lock.sv > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
for s in $SEEDS; do "$O/obj/Vtb_svc_att_pvq_lock" +seed=$s $ARGS > "$O/run_s$s.log" 2>&1 & done; wait
RC=0
for s in $SEEDS; do echo "== seed $s"; grep -E "^PVQ_LOCK|^PASS|^FAIL|^CAUGHT|^MISSED" "$O/run_s$s.log"; grep -h "MEM_COV.*u_pvq_mem" "$O/run_s$s.log" | sed -E 's/.*(u_m|u_mm|u_f)\./\1./' || true
  if [ "$FORM" = sel ]; then L=$(grep -h "^PVQ_LOCK_COV" "$O/run_s$s.log" | head -1)
    for k in writes back_to_back full write_in_drain write_at_move; do v=$(echo "$L" | sed -nE "s/.* $k=([0-9]+).*/\1/p"); [ -n "$v" ] && [ "$v" -ge "$MIN_SEL" ] || { echo "FAIL seed $s: $k=${v:-none} below $MIN_SEL"; RC=1; }; done
  else
  L=$(grep -h "MEM_COV .*u_m\..*u_pvq_mem " "$O/run_s$s.log" | head -1)
  for k in writes ptr_moves; do v=$(echo "$L" | sed -nE "s/.* $k=([0-9]+).*/\1/p"); [ -n "$v" ] && [ "$v" -ge "$MIN_COV" ] || { echo "FAIL seed $s: u_pvq_mem $k=${v:-none} below $MIN_COV"; RC=1; }; done; fi
  # a counter is not an observation: the mutant must differ from the flop form in a FAULT-FREE cycle (fault_code 0), the macro form must never differ
  C=$(grep -h "^PVQ_LOCK_CLEAN" "$O/run_s$s.log" | head -1)
  mc=$(echo "$C" | sed -nE 's/.*macro_mismatch_fault_free=([0-9]+).*/\1/p'); xc=$(echo "$C" | sed -nE 's/.*mutant_mismatch_fault_free=([0-9]+).*/\1/p')
  [ "${mc:-1}" = 0 ] && [ "${xc:-0}" -gt 0 ] || { echo "FAIL seed $s: mutant $MUT not caught in fault-free cycles (macro_mismatch_fault_free=${mc:-none} mutant_mismatch_fault_free=${xc:-none})"; RC=1; }
  if [ "$MODE" = 2 ]; then fc=$(sed -nE 's/.*fault_cycles=([0-9]+).*/\1/p' "$O/run_s$s.log" | head -1); [ "${fc:-1}" = 0 ] || { echo "FAIL seed $s: mode 2 is legal stimulus but $fc cycles carry a fault flag"; RC=1; }; fi
  grep -qE "^PASS" "$O/run_s$s.log" && ! grep -qE "^FAIL" "$O/run_s$s.log" || { echo "FAIL seed $s: form m does not PASS"; RC=1; }
done
exit $RC

#!/usr/bin/env bash
# SVC-LO-PVQ mechanism gate (bench by PR-REVIEW-2 for #661, mode 2 and the verdict by SVC-LO-RTL): the P.V buffer pointer logic of
# dsdv_svc_att.sv (COPIED into tb_pvq_mini.sv, not the wrapper itself) with the flop array against dsdv_svc_mem_ar + the SRAM
# model, every cycle: pb, faults 15 / 19, dr_on, p_i.  Modes 0 stress, 1 job-like, 2 job-like with ownership flips inside a
# drain; seeds $SEEDS.  PASS needs: form 1 (the PR) 0 mismatching cycles in every run; forms 2-6 caught in every run (form 8 of the bench is declared but has no logic: it equals form 1 and is not judged);
# form 7 (read pointer without the pvown term) caught in every run of modes 0 and 2; and every run reached writes, drained
# beats, a full buffer, writes to the row being read and to the row the pointer moves to; modes 0 and 2 reached ownership
# flips in a drain.  This gates the define for stage 1; the wrapper run (run_att_mem.sh FDEFS / MDEFS) is owed before sign-off.
# Run from the repo root: run_pvq_mini.sh <out dir>.  About 6 GB, minutes.
set -euo pipefail
O=$(realpath -m "$1"); SEEDS=${SEEDS:-"1 2 3"}; NCYC=${NCYC:-2000000}
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; M=physical/asap7_memory_macros_v2
mkdir -p "$O"
"$VL" --binary --top-module tb_pvq_mini -Mdir "$O/obj" -j 8 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -MAKEFLAGS OBJCACHE= -CFLAGS -O1 -GNCYC=$NCYC \
  rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v \
  rtl/dsrom_sys/s81_dv/svc_rs/tb_pvq_mini.sv > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
for m in 0 1 2; do for s in $SEEDS; do "$O/obj/Vtb_pvq_mini" +seed=$s +mode=$m > "$O/run_m${m}_s$s.log" 2>&1 & done; done; wait
RC=0; bad() { echo "FAIL $*"; RC=1; }
for m in 0 1 2; do for s in $SEEDS; do
  L="$O/run_m${m}_s$s.log"; H=$(grep -h "^PVQMINI seed=" "$L" || true)
  [ -n "$H" ] || { bad "mode $m seed $s: no summary line"; continue; }
  echo "$H"; grep -h "^PVQMINI form" "$L"
  grep -qE "^PVQMINI form 1 +PASS mismatch cycles=0 " "$L" || bad "mode $m seed $s: form 1 (the PR) does not match the flop form"
  for f in 2 3 4 5 6; do grep -qE "^PVQMINI form $f +CAUGHT " "$L" || bad "mode $m seed $s: control form $f not caught"; done
  [ "$m" = 1 ] || grep -qE "^PVQMINI form 7 +CAUGHT " "$L" || bad "mode $m seed $s: form 7 (pointer without pvown) not caught"
  for k in writes drained_beats full_cycles write_to_read_row write_to_next_row_at_move; do
    echo "$H" | grep -qE " $k=[1-9]" || bad "mode $m seed $s: $k is 0"; done
  [ "$m" = 1 ] || echo "$H" | grep -qE " own_flip_in_drain=[1-9]" || bad "mode $m seed $s: no ownership flip in a drain"
done; done
[ $RC = 0 ] && echo "PVQMINI VERDICT PASS ($(echo $SEEDS | wc -w) seeds x 3 modes, $NCYC cycles each)" || echo "PVQMINI VERDICT FAIL"
exit $RC

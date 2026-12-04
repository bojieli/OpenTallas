#!/usr/bin/env bash
# FUND-SVCATT: PV-SO ingress golden benches with OT_SVC_PVSO_WSTG off / on / on+mutant, normal and earliest launch.
# usage (repo root): tools/s81_dv/pv_so_assembly_1021/run_pvso_wstg.sh OUT
set -uo pipefail
O=$(realpath -m "$1"); mkdir -p "$O"; V=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator; bad=0
M=physical/asap7_memory_macros_v2/ot_sram_1r1w_32x64_m1/ot_sram_1r1w_32x64_m1.v; D=rtl/dsrom_sys/s81_dv/pv_so; T=tools/s81_dv/pv_so_assembly_1021
for arm in off on mut; do
  case $arm in off) DEF=();; on) DEF=(-DOT_SVC_PVSO_WSTG);; mut) DEF=(-DOT_SVC_PVSO_WSTG -DOT_SVC_PVSO_WSTG_MUT);; esac
  for h in h8 h16; do
    if [ $h = h8 ]; then top=tb_pv_so_h8; SRC=($D/dsdv_pv_so_ingress_h8.sv $D/dsdv_pv_half_join_h8.sv $T/tb_pv_so_h8.sv); pass=H8_PVSO_PASS
    else top=tb_pv_so_ingress; SRC=($D/dsdv_pv_so_ingress.sv $T/tb_pv_so_ingress.sv); pass=PVSO_PASS; fi
    B=$O/${arm}_$h; mkdir -p $B
    $V --binary --timing -j 8 -Wno-fatal -Wno-WIDTH "${DEF[@]}" --top-module $top -Mdir $B/obj rtl/hdc/v41x/ot_hdc_v41x_kreg.sv \
      rtl/dsrom_sys/s81_ctrl/ot_s81_svc_job.sv $M "${SRC[@]}" > $O/build_${arm}_$h.log 2>&1 || { echo "BUILD_FAIL $arm $h"; tail -20 $O/build_${arm}_$h.log; bad=1; continue; }
    for tight in 0 1; do
      L=$O/run_${arm}_${h}_t$tight.log; $B/obj/V$top +mut=0 +tight=$tight > $L 2>&1; rc=$?
      if grep -q "^$pass" $L; then v=PASS; else v=FAIL; fi
      echo "$arm $h tight=$tight $v rc=$rc :: $(grep -E 'PASS|MISMATCH|RESULT|CADENCE|TIGHT|NOT_READY|TIMEOUT|Fatal' $L | tail -2 | cut -c1-160 | tr '\n' ' ')"
      if [ $arm = mut ]; then [ $v = FAIL ] || bad=1; else [ $v = PASS ] || bad=1; fi
    done
    if [ $arm = on ]; then
      muts="1 2 3 4 5"; [ $h = h16 ] && muts="1 2 3 4 5 6 7"
      for m in $muts; do
        L=$O/run_${arm}_${h}_mut$m.log; $B/obj/V$top +mut=$m > $L 2>&1
        if grep -qE "PVSO_CAUGHT" $L; then echo "$arm $h bench-mutant $m caught"; else echo "$arm $h bench-mutant $m MISSED"; bad=1; fi
      done
    fi
  done
done
[ $bad = 0 ] && echo "PVSO_WSTG_GATE PASS" || echo "PVSO_WSTG_GATE FAIL"; exit $bad

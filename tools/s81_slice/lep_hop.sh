#!/usr/bin/env bash
# lep_hop.sh OUT : edges of the stage hop through the s_0N lep (tb_s81sl_lep_hop.sv), and which mu_c leads the RTL accepts (cwd = repo root).
# One build per define set; prints LEP_HOP lines, `cfg=` names the set.
set -u
O=$(realpath -m "${1:?out}"); mkdir -p "$O"
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
F=physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lep.sv
LIB="rtl/common/ot_link_credit.sv rtl/lib/ot_rst_relay.sv rtl/lib/ot_rst_relay_tree3.sv rtl/lib/ot_sram_oldread_wreg.sv rtl/lib/ot_sram_showahead_1r1w.sv
 physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r2c2/ot_sram_1r1w_512x128_m4_r2c2.v"
one() { local n=$1; shift
  $V --binary --timing -O2 --x-assign unique --x-initial unique -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-lint -Wno-style "$@" --top-module tb_lep_hop -Mdir $O/$n \
    $LIB $F rtl/dsrom_sys/s81_dv/slice/test/tb_s81sl_lep_hop.sv --build-jobs ${J:-4} > $O/$n.build.log 2>&1 || { echo "BUILD_FAIL $n"; grep -m5 %Error $O/$n.build.log; return 1; }
  if [ $n = base ]; then
    for l in 0 1 2 3 4 5 6; do $O/$n/Vtb_lep_hop +W=1 +LEAD0=$l | grep '^LEP_HOP' | sed "s/^/cfg=$n first /"; done
    for g in 0 1 3 4; do for l in 0 1 2 3 4 5; do $O/$n/Vtb_lep_hop +W=2 +LEAD0=4 +LEAD=$l +GAP=$g | grep '^LEP_HOP' | sed "s/^/cfg=$n next /"; done; done
  else $O/$n/Vtb_lep_hop +W=1 +LEAD0=4 | grep '^LEP_HOP' | sed "s/^/cfg=$n first /"; fi
  for d in 0 1 2 3 4; do $O/$n/Vtb_lep_hop +W=4 +LEAD0=1 +LEAD=1 +LD=$d | grep '^LEP_HOP' | sed "s/^/cfg=$n credit /"; done; }   # 320 beats through a longer credit loop
D=+define+OT_S81SL_LEP_
one crp0 ${D}WREP5; one base ${D}CRP2 ${D}WREP5; one rip1 ${D}CRP2 ${D}WREP5 ${D}RIP1; one txp1 ${D}CRP2 ${D}WREP5 ${D}RIP1 ${D}TXP1; one rxq1 ${D}CRP2 ${D}WREP5 ${D}RIP1 ${D}RXQ1; one txp3 ${D}CRP2 ${D}WREP5 ${D}RIP3 ${D}ROS3 ${D}TXP3

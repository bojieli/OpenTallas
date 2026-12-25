#!/bin/bash
# xout_x4_bench.sh <outdir>  (cwd = repo root): S81-DSDV-OUTLINE 12-17 FOUR-STATE (X) check of the XOUT stages with iverilog (Verilator is 2-state).
#   ring stop: tb_s81sl_rstop_xout_x4, K = 0..4 must PASS, the MUT_XORST mutant (chain valid bits without reset) must FAIL for K = 1..4
#   xs4      : tb_s81sl_xs4_x4, XOUT 0 / 1 / 4 must PASS, MUT_FRST (fault chain without reset) with XOUT4 must FAIL
# Exit 0 = every expected verdict.
set -u; O=${1:?outdir}; mkdir -p "$O"; SL=rtl/dsrom_sys/s81_dv/slice; bad=0; M=physical/asap7_memory_macros_v2
chk() { local n=$1 e=$2 f=$3; shift 3
  iverilog -g2012 -o "$O/$n.vvp" "$@" || { echo "BUILD_FAILED $n"; bad=1; return; }
  local v=$(timeout 900 vvp "$O/$n.vvp" 2>&1 | grep -m1 -E "^(PASS|FAIL) ")
  echo "$n: $v   (expected $e)"; echo "$v" | grep -q "^$e" || { echo "  $n: not the expected $e"; bad=1; }
  rm -f "$O/$n.vvp"; }
for k in 0 1 2 3 4; do
  chk x4_rstop_k${k} PASS - -DTB_X4_K=$k rtl/lib/ot_rst_relay.sv $SL/ot_s81sl_rstopt_xo.sv $SL/test/tb_s81sl_rstop_xout_x4.sv
  [ $k -ge 1 ] && chk x4_rstop_k${k}_mut FAIL - -DTB_X4_K=$k -DOT_S81SL_RSTOP_MUT_XORST rtl/lib/ot_rst_relay.sv $SL/ot_s81sl_rstopt_xo.sv $SL/test/tb_s81sl_rstop_xout_x4.sv
done
# xs4: macros as blackboxes (the behavioural macro models are Verilator-only syntax); the pq core / calendar bind file is not needed
XF="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv $M/ot_rom_4096x72_m8/ot_rom_4096x72_m8_bb.v $M/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2_bb.v $M/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1_bb.v $SL/ot_s81sl_xs_ctl.sv ${XS4_SRC:-$SL/ot_s81sl_xs4.sv} $SL/test/tb_s81sl_xs4_x4.sv"
D0="-DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0"
chk x4_xs4_x0 PASS - $D0 $XF
chk x4_xs4_x1 PASS - $D0 -DOT_S81SL_XS4_XOUT1 $XF
chk x4_xs4_x4 PASS - $D0 -DOT_S81SL_XS4_XOUT4 $XF
chk x4_xs4_x4_mut FAIL - $D0 -DOT_S81SL_XS4_XOUT4 -DOT_S81SL_XS4_MUT_FRST $XF
[ $bad = 0 ] && echo "XOUT_X4_GATE PASS" || echo "XOUT_X4_GATE FAIL"
exit $bad

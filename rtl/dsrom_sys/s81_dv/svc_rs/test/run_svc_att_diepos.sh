#!/bin/bash
# run_svc_att_diepos.sh OUTDIR   (SVC-DIEPOS)  The attention share as bound (DIE_ID 0, ROWX 0), without and with -DOT_SVC_DIEPOS, at die positions 0 .. 3.
# Bound form: ATT=file TB_ATT=module DEFS='-D...'.  Expected: off = right only at position 0 (the fault); on = right at all four; on without a position in CFG = fault 25.
set -u
cd "$(dirname "$0")/../../../../.."; O=$(realpath -m "$1"); V=${VL:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; D=rtl/dsrom_sys/s81_dv/svc_rs; mkdir -p "$O"
awk '/^module tb_rowx_hbm/{p=1} p{print} /^endmodule/{if(p)exit}' $D/test/tb_dsdv_svc_rowx.sv | sed 's/#(parameter integer DIE = 0) (/(input integer die_i,/; s/mem(DIE, /mem(die_i, /' > "$O/hbm.sv"
E=${ENG:-rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv}; M=$(basename $E .sv)
awk -v m="^module $M\\\\y" '$0 ~ m{p=1} {print} p&&/^ *\);/{print "endmodule"; exit}' $E > "$O/eng_stub.sv"
awk '/^module ot_s81_svc_rt2_load_calendar\y/{p=1} p{print} /^endmodule/{if(p)exit}' $E >> "$O/eng_stub.sv"
SRC="$O/eng_stub.sv $O/hbm.sv rtl/hdc/v41x/ot_hdc_v41x_kreg.sv rtl/hdc/ot_hdc_delay.sv physical/asap7_memory_macros/ot_sram_1r1w_256x256_m2_r2c2/ot_sram_1r1w_256x256_m2_r2c2.v ${ATT:-$D/dsdv_svc_att.sv} $D/test/tb_svc_att_diepos.sv"
bad=0
for v in off on; do
  X=""; [ $v = on ] && X=-DOT_SVC_DIEPOS
  $V --binary --timing -j 4 --build-jobs 4 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -DOT_SVC_ALLQ ${DEFS:-} ${VLIB:-} ${TB_ATT:+-DTB_ATT=$TB_ATT} $X --top-module tb_svc_att_diepos -Mdir "$O/obj_$v" $SRC > "$O/build_$v.log" 2>&1 \
    || { echo "BUILD FAILED $v"; grep '^%Error' "$O/build_$v.log" | head -12; bad=1; continue; }
  for p in 0 1 2 3; do for s in 1 2; do
    l=$("$O/obj_$v/Vtb_svc_att_diepos" +pos=$p +seed=$s | grep '^DIEPOS'); echo "$v $l"
    w=PASS; [ $v = off ] && [ $p != 0 ] && w=FAIL
    case "$l" in *verdict=$w) ;; *) echo "NOT EXPECTED: $v $p $s"; bad=1;; esac
  done; done
  [ $v = on ] && { l=$("$O/obj_on/Vtb_svc_att_diepos" +pos=1 +seed=1 +nocfg=1 | grep '^DIEPOS'); echo "on $l"; case "$l" in *"fault 02000000 verdict=FAIL") ;; *) echo "NOT EXPECTED: nocfg"; bad=1;; esac; }
done
[ $bad = 0 ] && echo "DIEPOS_GATE PASS" || echo "DIEPOS_GATE FAIL"; exit $bad

#!/bin/bash
# QC-PIPE-RTL 12-24: bench_status.sh OUT 'DEFINES' [seed]   e.g. OUT '+define+PAD=6 +define+DB=6 +define+DV=6 +define+DF=6' 3
# Delayed red status nets (busy/rd_v/fault) into qfd_dv_s5_su8_rst3; PASS iff the delayed copy is never idle earlier than the native one.
# Expect: DB=DV=DF<=PAD PASS; DB or DV... =PAD+1 FAIL (control).  +define+FAULT = unterminated segment (red fault); DF > DB control FAILs.
set -u; O=$1; mkdir -p "$O/rtl"; cd "$(git rev-parse --show-toplevel)"
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
awk '/^module qfd_dv_s5_rst2/{p=1} /^module qfd_dv_s5_red /{p=1} p{print} p&&/^endmodule/{p=0}' rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv > "$O/rtl/red_only.sv"
awk '/^module ot_hdc_vline/{p=1} p{print} p&&/^endmodule/{exit}' rtl/hdc/ot_hdc_sfu.sv > "$O/rtl/vline.sv"
"$V" --binary --timing -O1 -j 4 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --x-assign 0 --x-initial 0 $2 --top-module tb_su8_status \
  rtl/qwen_dv/s5/qfd_dv_s5_su8.sv rtl/qwen_dv/s5/qfd_dv_s5_su8_rst3.sv "$O/rtl/red_only.sv" rtl/hdc/ot_hdc_vreduce.sv rtl/hdc/ot_hdc_delay.sv \
  rtl/hdc/ot_hdc_fastfp.sv "$O/rtl/vline.sv" rtl/test/qwen_dv/s5/su8/tb_su8_status.sv -Mdir "$O/obj" > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
"$O/obj/Vtb_su8_status" +seed=${3:-1} | tee "$O/run.log" | grep SU8_STATUS; grep -q 'SU8_STATUS PASS' "$O/run.log"

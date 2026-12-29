#!/bin/bash
# QC-PIPE-RTL 12-25: bench.sh OUT VREG [seed]   rp1 register stage (VREG=1) vs the frozen original (rp1_ref.sv/kept_ref.sv, taken from main before this change).
# PASS iff ctl_cmd/ctl_chd/fault equal in the same cycle and vtw_* equal the reference delayed by 1 cycle (VREG=1) / same cycle (VREG=0).
# VREG=2: chd_q arrives one cycle early, all outputs equal the reference in the same cycle; controls early_sel/early_arm/early_nom/early_pad.
# Controls: MUT=sel (select not delayed) / MUT=data (data not delayed) / MUT=arm (arm_d stuck) must FAIL.
set -u; O=$1; mkdir -p "$O/rtl"; cd "$(git rev-parse --show-toplevel)"
D=rtl/test/qwen_dv/s5/s8/rp1reg; S=rtl/qwen_dv/s5/s8
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
awk '/^module qfd_dv_s5_rst2/{p=1} p{print} p&&/^endmodule/{p=0}' rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv > "$O/rtl/rst2.sv"
cp $S/qfd_dv_s8_rp1.sv "$O/rtl/rp1.sv"; cp $S/qfd_dv_s8_kept.sv "$O/rtl/kept.sv"
case "${MUT:-}" in
 sel)  sed -i 's/assign w = arm_d & c519_d & c518_d;/assign w = arm \& c519 \& c518;/' "$O/rtl/kept.sv";;
 data) sed -i 's/assign rp_data_m=rp_data_r;/assign rp_data_m=rp_data;/' "$O/rtl/rp1.sv";;
 arm)  sed -i "s/arm_d <= arm; c519_d/arm_d <= 1'b1; c519_d/" "$O/rtl/kept.sv";;
 early_sel) sed -i 's/w_q <= d & c519_e & c518_e;/w_q <= d \& c518_e;/' "$O/rtl/kept.sv";;
 early_arm) sed -i 's/w_q <= d & c519_e & c518_e;/w_q <= c519_e \& c518_e;/' "$O/rtl/kept.sv";;
 early_nom) sed -i 's/{NW{chd_q\[519\]}}/{NW{dd_q[519]}}/' "$O/rtl/rp1.sv";;
 early_pad) sed -i 's/assign chd_i=chd_r;/assign chd_i=chd_q;/' "$O/rtl/rp1.sv";;
esac
[ -z "${MUT:-}" ] || ! { cmp -s $S/qfd_dv_s8_rp1.sv "$O/rtl/rp1.sv" && cmp -s $S/qfd_dv_s8_kept.sv "$O/rtl/kept.sv"; } || { echo "MUT $MUT changed nothing"; exit 2; }
"$V" --binary --timing -O1 -j 4 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD --x-assign 0 --x-initial 0 -DVREG=$2 --top-module tb \
  "$O/rtl/rst2.sv" "$O/rtl/rp1.sv" "$O/rtl/kept.sv" $D/rp1_ref.sv $D/kept_ref.sv $D/tb_rp1reg.sv -Mdir "$O/obj" > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
"$O/obj/Vtb" +seed=${3:-1} | tee "$O/run.log" | grep RP1REG; grep -q 'RP1REG.*PASS' "$O/run.log"

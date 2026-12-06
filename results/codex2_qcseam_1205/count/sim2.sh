#!/bin/bash
set -eu
s=/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002p_1204/rtl/common
iverilog -g2012 -s compare -o compare.vvp compare.sv "$s/ot_dp_clk_landing_ca.sv" "$s/ot_dp_clk_landing.sv" "$s/ot_meso_fifo.sv" > compile2.log 2>&1
vvp compare.vvp +offset=2100 +extra=1

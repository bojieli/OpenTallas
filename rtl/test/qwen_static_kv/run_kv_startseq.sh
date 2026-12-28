#!/bin/bash
# run_kv_startseq.sh [TREE_RTL] OUT : die start sequence vs hg ectl reset release (first input >= release + 8), with red controls.
# SKEW 170 = latest hg ectl release (2247) - hub_Wi release (2077), reset_tree.py offsets of n30w8r3u_hb 9cf4a6e5c783.
# First input = first calendar start: ASSUMES no kgo can precede it (KV jobs reach kvs_ctl over the d2d link); hroot, ep, slg not simulated.
set -u
D=$(cd "$(dirname "$0")" && pwd); if [ $# -ge 2 ]; then W=$1; O=$2; else W=$(cd "$D/../.." && pwd); O=${1:?OUTDIR}; fi; mkdir -p "$O"; Q=$W/qwen_sys; T=$W/test/qwen_static_kv
python3 -I $D/kv_startseq_gen.py $T/tb_kv_boot_order.sv $O/tb.sv || exit 2
{ echo '`timescale 1ns/1ps'; sed -n '/^module ot_qwen_d2d_recovery_sfm/,/^endmodule/p' "$Q/d2d_static_20261015/ot_qwen_d2d_sfm.sv"
 echo "module ot_sram_1rw_256x64_m4_r2c2(input clk,ce_in,we_in,input [7:0] addr_in,input [63:0] wd_in,w_mask_in,output reg [63:0] rd_out,input [1:0] rr_en,input [11:0] rr_addr,input [1:0] cr_en,input [11:0] cr_sel);"
 echo " reg [63:0] m[0:255]; always @(posedge clk) if(ce_in) begin if(we_in) m[addr_in]<=wd_in; else rd_out<=m[addr_in]; end"
 echo "endmodule"; } > $O/part.sv
F=("$W/lib/ot_reset_sync.sv" "$Q/ot_qwen_sys_rst_seq.sv" "$Q/host_20261013/qkd_host_rst_role_pins.sv" "$Q/reset_tree_20261013/ot_qwen_rst_root.sv" "$Q/reset_tree_20261013/qkd_hubwi_rst_glue.sv" "$Q/static_kv_20261014/qkd_static_kv_boot_dispatch.sv" "$Q/kv_host_obs_20261019/qkd_d2d_boot_event_bridge.sv" "$Q/d2d_static_20261015/ot_qwen_d2d_cal_seq_bc4.sv" "$Q/d2d_static_20261015/qkd_d2d_cal_seq_bc4.sv" "$Q/host_20261013/qkd_host_program_loader_target.sv" "$W/qwen_split/ot_pair_boot_hold.sv" "$O/part.sv" "$O/tb.sv")
c(){ n=$1; want=$2; shift 2; a=(); for p in "$@"; do a+=("-Ptb_kv_boot_order.$p"); done
 ( iverilog -g2012 -I"$Q/d2d_static_20261015" -s tb_kv_boot_order "${a[@]}" -o $O/$n.vvp "${F[@]}" && vvp -n $O/$n.vvp ) > $O/$n.log 2>&1; echo "$n want $want got $(grep -oE 'BOOT_ORDER_(PASS|FAIL)' $O/$n.log | tail -1)"; grep -E 'first-input checks' $O/$n.log; }
c chain8          PASS HOLD=1 &
c images_not_sent PASS HOLD=1 HM=1 NREN=1 &
c chain0          PASS HOLD=1 NSTAGE=0 &
c red_early_job   FAIL HOLD=1 EARLY=1 &
c red_long_chain  FAIL HOLD=1 NSTAGE=15000 &
wait
if grep -q BOOT_ORDER_PASS "$O/chain8.log" && grep -q BOOT_ORDER_PASS "$O/chain0.log" && grep -q BOOT_ORDER_PASS "$O/images_not_sent.log" && grep -q BOOT_ORDER_FAIL "$O/red_early_job.log" && grep -q BOOT_ORDER_FAIL "$O/red_long_chain.log"; then echo KV_STARTSEQ_BENCH_PASS; else echo KV_STARTSEQ_BENCH_FAIL; exit 1; fi

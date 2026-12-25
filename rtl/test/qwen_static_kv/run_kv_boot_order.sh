#!/bin/bash
# run_kv_boot_order.sh OUTDIR : the KV die after a renewed host reset, with hub_Wi's reset module (qkd_hubwi_rst_glue).  All cases in parallel, about 2 min.
# Boot order (tb_kv_boot_order): the link calendar starts only after all images are installed again.  Drain (tb_kv_host_rst_drain): the host link
# loses no word unless the host keeps sending.  Needs EPOCH_LRST in ot_qwen_d2d_sfm.sv.
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); O=$(mkdir -p "${1:?OUTDIR}" && cd "$1" && pwd); Q=$W/qwen_sys; T=$W/test/qwen_static_kv; bad=0; names=()
grep -q EPOCH_LRST "$Q/d2d_static_20261015/ot_qwen_d2d_sfm.sv" || { echo "ot_qwen_d2d_sfm.sv has no EPOCH_LRST"; exit 2; }
{ echo '`timescale 1ns/1ps'; sed -n '/^module ot_qwen_d2d_recovery_sfm/,/^endmodule/p' "$Q/d2d_static_20261015/ot_qwen_d2d_sfm.sv"
  cat <<'X'
module ot_sram_1rw_256x64_m4_r2c2(input clk,ce_in,we_in,input [7:0] addr_in,input [63:0] wd_in,w_mask_in,output reg [63:0] rd_out,input [1:0] rr_en,input [11:0] rr_addr,input [1:0] cr_en,input [11:0] cr_sel);
 reg [63:0] m[0:255]; always @(posedge clk) if(ce_in) begin if(we_in) m[addr_in]<=wd_in; else rd_out<=m[addr_in]; end
endmodule
X
} > "$O/part.sv"
RST=("$W/lib/ot_reset_sync.sv" "$Q/ot_qwen_sys_rst_seq.sv" "$Q/host_20261013/qkd_host_rst_role_pins.sv" "$Q/reset_tree_20261013/ot_qwen_rst_root.sv" "$Q/reset_tree_20261013/qkd_hubwi_rst_glue.sv")
BO=("${RST[@]}" "$Q/static_kv_20261014/qkd_static_kv_boot_dispatch.sv" "$Q/kv_host_obs_20261019/qkd_d2d_boot_event_bridge.sv" "$Q/d2d_static_20261015/ot_qwen_d2d_cal_seq_bc4.sv"
 "$Q/d2d_static_20261015/qkd_d2d_cal_seq_bc4.sv" "$Q/host_20261013/qkd_host_program_loader_target.sv" "$W/qwen_split/ot_pair_boot_hold.sv" "$O/part.sv" "$T/tb_kv_boot_order.sv")
DR=("${RST[@]}" "$Q/missing_masters_20261007/ot_qfd_link_adapter.sv" "$W/dsrom_sys/s81_ph/ot_s81ph_mem1r1w.sv" "$T/tb_kv_host_rst_drain.sv")
c() { local top=$1 n=$2 want=$3 p a=(); shift 3; names+=("$n $want"); for p in "$@"; do a+=("-P$top.$p"); done; local -n F=$([ $top = tb_kv_boot_order ] && echo BO || echo DR)
  ( iverilog -g2012 -I"$Q/d2d_static_20261015" -s $top "${a[@]}" -o "$O/$n.vvp" "${F[@]}" && vvp -n "$O/$n.vvp" ) > "$O/$n.log" 2>&1 & }
B=tb_kv_boot_order; D=tb_kv_host_rst_drain
c $B as_bound         FAIL FIX=0
c $B gate             PASS
c $B images_not_sent  PASS HM=1 NREN=1
c $B sent_too_early   PASS HM=2 NREN=1
c $B images_partial   PASS HM=3 NREN=1
c $B wrong_link_base  PASS HM=4 NREN=1
c $B wrong_base_hold  PASS HM=4 NREN=1 HOLD=1
c $B hold_good        PASS HOLD=1
c $B control_unordered FAIL ORD=0 NREN=1
c $B begin_before_rst PASS FIX=0 SWB=1
c $D drain_stops      PASS
c $D drain_quiet      PASS HM=1
c $D drain_never      FAIL HM=2
c $D control_no_wait  FAIL MUT=1
wait
for l in "${names[@]}"; do read -r n want <<< "$l"; got=$(grep -oE 'PASS|FAIL' "$O/$n.log" | tail -1); [ "$got" = "$want" ] || bad=1; echo "$n want $want got ${got:-NO-RESULT}"; done
[ $bad = 0 ] && echo KV_BOOT_ORDER_BENCH_PASS || { echo KV_BOOT_ORDER_BENCH_FAIL; exit 1; }

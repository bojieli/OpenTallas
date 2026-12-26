#!/bin/bash
# synth_glue_stages.sh STAGES_DIR WORK    (S81-RTL-MAIN 2026-12-25)
# Structure after a flat synthesis of the staged face wrapper (all OT_QC_GS_* switches, no library): every register copy that was written must still be there
# (equal registers with only a keep attribute are merged; each copy stands in its own kept module).  Counts are exact; --mutate drops the kept boundary and must fail.
set -eu
S=$(readlink -f "$1"); W=$(mkdir -p "$2" && readlink -f "$2"); MUT=${3:-}; cd "$(dirname "$0")/../../.."
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}; Q=rtl/qwen_split; D=rtl/qwen_sys/d2d_static_20261015
DEF="-DSYNTHESIS -DOT_QC_GS_REC -DOT_QC_GS_HEAD -DOT_QC_GS_GO -DOT_QC_GS_EMB"
cp "$S"/*.sv "$W/"; [ "$MUT" = --mutate ] && sed -i '/^(\* keep_hierarchy = "yes" \*)$/d' "$W/qfd_sys_face_lctx3_core.sv"
echo '(* blackbox *) module ot_rom_4096x72_m8 #(parameter VIAMAP="",INSTANCE="")(input clk,ce_in,input [11:0] addr_in,output [71:0] rd_out); endmodule' > "$W/rom_bb.v"
"$Y" -Q -q -l "$W/synth.log" -p "read_verilog -sv $W/rom_bb.v; read_verilog -sv $DEF -I$Q -I$D $W/ot_qwen_d2d_cal_sysface32_rr.sv $W/qfd_syscal_lctx3_rr.sv $W/ot_qwen_d2d_cal_sysface32_rr2.sv $W/qfd_syscal_lctx3_rr2.sv $W/ot_qc_dq_sel.sv $W/ot_qc_ishdr.sv $W/qfd_sys_face_lctx3_core.sv $W/qfd_sys_face_lctx3_wrapped.sv $Q/qfd_sf_rx_pre.sv $Q/qfd_sys_face_record_port_n32p.sv $Q/mu/qfd_mu_head_context_tx_lctx32p.sv $Q/mu/qfd_mu_head_context_tx_lctx32_helpers.sv $Q/qfd_sysface_reset_same3.sv $Q/qfd_sysface_cfg_copy.sv $Q/qfd_sysface_cseq_single.sv $Q/qfd_sysface_select_local.sv $D/ot_qwen_d2d_cal_sysface32.sv $D/ot_qwen_d2d_cal_seq.sv
 chparam -set MU 1 -set MU_HEAD 1 -set ROPE 1 qfd_sys_face_lctx3_wrapped; synth -flatten -noabc -top qfd_sys_face_lctx3_wrapped; tee -o $W/names.txt select -list t:*ot_qc_gs_* t:*ot_qwen_evdec_ff*" > "$W/out" 2>&1 || { tail -4 "$W/out"; echo SYNTH_BROKEN; exit 3; }
rc=0; want() { local n; n=$(grep -cE "$1" "$W/names.txt" || true); [ "$n" = "$2" ] && echo "copies $1 = $n" || { echo "COPIES_LOST $1: $n, written $2"; rc=1; }; }
want u_gs_pre_q 5; want u_gs_rxv_q 3; want u_gs_hold_q 1; want u_gs_new_q 1; want u_gs_sel_q 1; want u_gs_desc_we_q 12; want 'u_gs_begin|u_gs_auth' 2; want u_gs_ego 1; want u_gs_ff 2; want 'u_cal_t.*g_evend' 2; want 'u_cal_e.*g_evhdr' 10
[ $rc = 0 ] && echo GLUE_STAGES_SYNTH_PASS || echo GLUE_STAGES_SYNTH_FAIL; exit $rc

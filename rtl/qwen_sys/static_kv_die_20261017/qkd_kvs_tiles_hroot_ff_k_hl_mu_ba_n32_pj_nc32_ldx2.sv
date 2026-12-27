`timescale 1ns/1ps
// LDX 2 forms: DERIVED by tools/qwen_kv_die/derive_kvs_tiles_ldx.py --ldx2 from qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv
// and physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv (do not edit).  Read together with the _ldx file; adds modules only.

module qkd_kvs_grp_l2 (
    input wire ck,
    input wire rst_n,
    input wire [0:0] afk,
    input wire [0:0] afv,
    input wire [0:0] afu,
    input wire hck,
    input wire hrst_n,
    input wire [1:0] slg__cfg_stack,
    input wire [2:0] slg__cfg_group,
    input wire [37:0] kreq,
    input wire [14:0] vreq,
    input wire [12:0] x__est,
    input wire [17:0] x__tok,
    input wire [15:0] x__tep,
    output wire [1055:0] rsp,
    output wire [1061:0] krsp,
    output wire [0:0] af__fault,
    output wire [0:0] y__est__0_1,
    output wire [17:0] y__tok,
    output wire [15:0] y__tep,
    input wire [270:0] i_ctl,
    input wire [304:0] i_pc0,
    input wire [304:0] i_pc1,
    input wire [304:0] i_pc2,
    input wire [304:0] i_pc3,
    output wire [127:0] o_pc0,
    output wire [127:0] o_pc1,
    output wire [127:0] o_pc2,
    output wire [127:0] o_pc3,
    output wire [270:0] o_dn,
    input wire [143:0] i_up,
    output wire [143:0] o_ctl
);
    wire [7:0] bcdc0__cfg_addr = i_ctl[7:0];
    wire [63:0] bcdc0__cfg_data = i_ctl[71:8];
    wire [0:0] bcdc0__cfg_last = i_ctl[183:183];
    wire [0:0] bcdc1__cfg_last = i_ctl[185:185];
    wire [0:0] bcdc2__cfg_last = i_ctl[187:187];
    wire [0:0] bcdc3__cfg_last = i_ctl[189:189];
    wire [0:0] bcdc0__cfg_we = i_ctl[184:184];
    wire [0:0] bcdc1__cfg_we = i_ctl[186:186];
    wire [0:0] bcdc2__cfg_we = i_ctl[188:188];
    wire [0:0] bcdc3__cfg_we = i_ctl[190:190];
    wire [0:0] bcdcf__cfg_last = i_ctl[191:191];
    wire [0:0] bcdcf__cfg_we = i_ctl[192:192];
    wire [7:0] bcdcf__cfg_addr = i_ctl[79:72];
    wire [63:0] bcdcf__cfg_data = i_ctl[143:80];
    wire [0:0] lcal__cfg_we = i_ctl[193:193];
    wire [0:0] phase__ctrl_go = i_ctl[182:182];
    wire [13:0] lcal__ctx_t = i_ctl[157:144];
    wire [15:0] lcal__epoch = i_ctl[173:158];
    wire [0:0] lcal__kgo = i_ctl[174:174];
    wire [5:0] lcal__layer = i_ctl[180:175];
    wire [0:0] lcal__vgo = i_ctl[181:181];
    wire [255:0] slg__actual_data__3 = i_pc0[255:0];
    wire [15:0] slg__actual_epoch__3 = i_pc0[271:256];
    wire [5:0] slg__actual_layer__3 = i_pc0[277:272];
    wire [9:0] slg__actual_sector__3 = i_pc0[287:278];
    wire [0:0] slg__actual_valid__3 = i_pc0[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__3 = i_pc0[289:289];
    wire [0:0] cf1__fault_in__3 = i_pc0[290:290];
    wire [0:0] drain__ctrl_fault_core__3 = i_pc0[291:291];
    wire [0:0] drain__ctrl_fault_hbm__3 = i_pc0[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__3 = i_pc0[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__3 = i_pc0[294:294];
    wire [0:0] drain__front_fault_go_hbm__3 = i_pc0[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__3 = i_pc0[296:296];
    wire [0:0] drain__front_hold_hbm__3 = i_pc0[297:297];
    wire [0:0] drain__front_idle_hbm__3 = i_pc0[298:298];
    wire [0:0] drain__ctrl_idle_core__3 = i_pc0[299:299];
    wire [0:0] drain__ctrl_idle_hbm__3 = i_pc0[300:300];
    wire [0:0] drain__ring_fault_core__3 = i_pc0[301:301];
    wire [0:0] drain__ring_fault_hbm__3 = i_pc0[302:302];
    wire [0:0] drain__ring_idle_core__3 = i_pc0[303:303];
    wire [0:0] drain__ring_idle_hbm__3 = i_pc0[304:304];
    wire [255:0] slg__actual_data__2 = i_pc1[255:0];
    wire [15:0] slg__actual_epoch__2 = i_pc1[271:256];
    wire [5:0] slg__actual_layer__2 = i_pc1[277:272];
    wire [9:0] slg__actual_sector__2 = i_pc1[287:278];
    wire [0:0] slg__actual_valid__2 = i_pc1[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__2 = i_pc1[289:289];
    wire [0:0] cf1__fault_in__2 = i_pc1[290:290];
    wire [0:0] drain__ctrl_fault_core__2 = i_pc1[291:291];
    wire [0:0] drain__ctrl_fault_hbm__2 = i_pc1[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__2 = i_pc1[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__2 = i_pc1[294:294];
    wire [0:0] drain__front_fault_go_hbm__2 = i_pc1[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__2 = i_pc1[296:296];
    wire [0:0] drain__front_hold_hbm__2 = i_pc1[297:297];
    wire [0:0] drain__front_idle_hbm__2 = i_pc1[298:298];
    wire [0:0] drain__ctrl_idle_core__2 = i_pc1[299:299];
    wire [0:0] drain__ctrl_idle_hbm__2 = i_pc1[300:300];
    wire [0:0] drain__ring_fault_core__2 = i_pc1[301:301];
    wire [0:0] drain__ring_fault_hbm__2 = i_pc1[302:302];
    wire [0:0] drain__ring_idle_core__2 = i_pc1[303:303];
    wire [0:0] drain__ring_idle_hbm__2 = i_pc1[304:304];
    wire [255:0] slg__actual_data__1 = i_pc2[255:0];
    wire [15:0] slg__actual_epoch__1 = i_pc2[271:256];
    wire [5:0] slg__actual_layer__1 = i_pc2[277:272];
    wire [9:0] slg__actual_sector__1 = i_pc2[287:278];
    wire [0:0] slg__actual_valid__1 = i_pc2[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__1 = i_pc2[289:289];
    wire [0:0] cf1__fault_in__1 = i_pc2[290:290];
    wire [0:0] drain__ctrl_fault_core__1 = i_pc2[291:291];
    wire [0:0] drain__ctrl_fault_hbm__1 = i_pc2[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__1 = i_pc2[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__1 = i_pc2[294:294];
    wire [0:0] drain__front_fault_go_hbm__1 = i_pc2[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__1 = i_pc2[296:296];
    wire [0:0] drain__front_hold_hbm__1 = i_pc2[297:297];
    wire [0:0] drain__front_idle_hbm__1 = i_pc2[298:298];
    wire [0:0] drain__ctrl_idle_core__1 = i_pc2[299:299];
    wire [0:0] drain__ctrl_idle_hbm__1 = i_pc2[300:300];
    wire [0:0] drain__ring_fault_core__1 = i_pc2[301:301];
    wire [0:0] drain__ring_fault_hbm__1 = i_pc2[302:302];
    wire [0:0] drain__ring_idle_core__1 = i_pc2[303:303];
    wire [0:0] drain__ring_idle_hbm__1 = i_pc2[304:304];
    wire [255:0] slg__actual_data__0 = i_pc3[255:0];
    wire [15:0] slg__actual_epoch__0 = i_pc3[271:256];
    wire [5:0] slg__actual_layer__0 = i_pc3[277:272];
    wire [9:0] slg__actual_sector__0 = i_pc3[287:278];
    wire [0:0] slg__actual_valid__0 = i_pc3[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__0 = i_pc3[289:289];
    wire [0:0] cf1__fault_in__0 = i_pc3[290:290];
    wire [0:0] drain__ctrl_fault_core__0 = i_pc3[291:291];
    wire [0:0] drain__ctrl_fault_hbm__0 = i_pc3[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__0 = i_pc3[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__0 = i_pc3[294:294];
    wire [0:0] drain__front_fault_go_hbm__0 = i_pc3[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__0 = i_pc3[296:296];
    wire [0:0] drain__front_hold_hbm__0 = i_pc3[297:297];
    wire [0:0] drain__front_idle_hbm__0 = i_pc3[298:298];
    wire [0:0] drain__ctrl_idle_core__0 = i_pc3[299:299];
    wire [0:0] drain__ctrl_idle_hbm__0 = i_pc3[300:300];
    wire [0:0] drain__ring_fault_core__0 = i_pc3[301:301];
    wire [0:0] drain__ring_fault_hbm__0 = i_pc3[302:302];
    wire [0:0] drain__ring_idle_core__0 = i_pc3[303:303];
    wire [0:0] drain__ring_idle_hbm__0 = i_pc3[304:304];
    wire [0:0] w_af__fault;
    wire [0:0] w_bcdc0__sink_we;
    wire [7:0] w_bcdc0__sink_addr;
    wire [63:0] w_bcdc0__sink_data;
    wire [0:0] w_bcdc0__sink_seal;
    wire [0:0] w_bcdc0__applied_hbm;
    wire [0:0] w_bcdc0__fault_core;
    wire [0:0] w_bcdc0__fault_hbm;
    wire [0:0] w_bcdc1__sink_we;
    wire [7:0] w_bcdc1__sink_addr;
    wire [63:0] w_bcdc1__sink_data;
    wire [0:0] w_bcdc1__sink_seal;
    wire [0:0] w_bcdc1__applied_hbm;
    wire [0:0] w_bcdc1__fault_core;
    wire [0:0] w_bcdc1__fault_hbm;
    wire [0:0] w_bcdc2__sink_we;
    wire [7:0] w_bcdc2__sink_addr;
    wire [63:0] w_bcdc2__sink_data;
    wire [0:0] w_bcdc2__sink_seal;
    wire [0:0] w_bcdc2__applied_hbm;
    wire [0:0] w_bcdc2__fault_core;
    wire [0:0] w_bcdc2__fault_hbm;
    wire [0:0] w_bcdc3__sink_we;
    wire [7:0] w_bcdc3__sink_addr;
    wire [63:0] w_bcdc3__sink_data;
    wire [0:0] w_bcdc3__sink_seal;
    wire [0:0] w_bcdc3__applied_hbm;
    wire [0:0] w_bcdc3__fault_core;
    wire [0:0] w_bcdc3__fault_hbm;
    wire [0:0] w_bcdcf__sink_we;
    wire [7:0] w_bcdcf__sink_addr;
    wire [63:0] w_bcdcf__sink_data;
    wire [0:0] w_bcdcf__sink_seal;
    wire [0:0] w_bcdcf__applied_hbm;
    wire [0:0] w_bcdcf__fault_core;
    wire [0:0] w_bcdcf__fault_hbm;
    wire [0:0] w_cf1__fault;
    wire [0:0] w_drain__drained;
    wire [0:0] w_drain__fault;
    wire [3:0] w_fcal__blk_go;
    wire [0:0] w_fcal__fault;
    wire [0:0] w_lcal__arm;
    wire [15:0] w_lcal__l_epoch;
    wire [5:0] w_lcal__l_layer;
    wire [3:0] w_lcal__l_put;
    wire [39:0] w_lcal__l_sector;
    wire [3:0] w_lcal__r_put;
    wire [39:0] w_lcal__r_sector;
    wire [15:0] w_lcal__r_epoch;
    wire [5:0] w_lcal__r_layer;
    wire [0:0] w_lcal__fault;
    wire [0:0] w_phase__ctrl_go_h;
    wire [0:0] w_phase__kgo_h;
    wire [0:0] w_phase__vgo_h;
    wire [13:0] w_phase__ctx_t_h;
    wire [15:0] w_phase__epoch_h;
    wire [5:0] w_phase__layer_h;
    wire [0:0] w_phase__fault_core;
    wire [0:0] w_phase__fault_hbm;
    wire [0:0] w_phase__idle_core;
    wire [0:0] w_phase__idle_hbm;
    wire [0:0] w_slg__rsp_valid;
    wire [1023:0] w_slg__rsp_data;
    wire [13:0] w_slg__rsp_t;
    wire [0:0] w_slg__rsp_v;
    wire [15:0] w_slg__rsp_epoch;
    wire [5:0] w_slg__rsp_layer;
    wire [0:0] w_slg__fault;
    qkd_kv_cfault_node #(.R(3), .STAGES(1), .MUT(0)) u_af (.ck(ck), .rst_n(rst_n), .fault_in({afu, afv, afk}), .fault(w_af__fault));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc0 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc0__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc0__cfg_last), .sink_we(w_bcdc0__sink_we), .sink_addr(w_bcdc0__sink_addr), .sink_data(w_bcdc0__sink_data), .sink_seal(w_bcdc0__sink_seal), .applied_hbm(w_bcdc0__applied_hbm), .fault_core(w_bcdc0__fault_core), .fault_hbm(w_bcdc0__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc1 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc1__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc1__cfg_last), .sink_we(w_bcdc1__sink_we), .sink_addr(w_bcdc1__sink_addr), .sink_data(w_bcdc1__sink_data), .sink_seal(w_bcdc1__sink_seal), .applied_hbm(w_bcdc1__applied_hbm), .fault_core(w_bcdc1__fault_core), .fault_hbm(w_bcdc1__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc2 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc2__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc2__cfg_last), .sink_we(w_bcdc2__sink_we), .sink_addr(w_bcdc2__sink_addr), .sink_data(w_bcdc2__sink_data), .sink_seal(w_bcdc2__sink_seal), .applied_hbm(w_bcdc2__applied_hbm), .fault_core(w_bcdc2__fault_core), .fault_hbm(w_bcdc2__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc3 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc3__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc3__cfg_last), .sink_we(w_bcdc3__sink_we), .sink_addr(w_bcdc3__sink_addr), .sink_data(w_bcdc3__sink_data), .sink_seal(w_bcdc3__sink_seal), .applied_hbm(w_bcdc3__applied_hbm), .fault_core(w_bcdc3__fault_core), .fault_hbm(w_bcdc3__fault_hbm));
    qkd_static_kv_boot_cdc #(.HAS_SEAL(0), .MUT(0)) u_bcdcf (.ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdcf__cfg_we), .cfg_addr(bcdcf__cfg_addr), .cfg_data(bcdcf__cfg_data), .cfg_last(bcdcf__cfg_last), .sink_we(w_bcdcf__sink_we), .sink_addr(w_bcdcf__sink_addr), .sink_data(w_bcdcf__sink_data), .sink_seal(w_bcdcf__sink_seal), .applied_hbm(w_bcdcf__applied_hbm), .fault_core(w_bcdcf__fault_core), .fault_hbm(w_bcdcf__fault_hbm));
    qkd_kv_cfault_node #(.R(4), .STAGES(1), .MUT(0)) u_cf1 (.ck(ck), .rst_n(rst_n), .fault_in({cf1__fault_in__0, cf1__fault_in__1, cf1__fault_in__2, cf1__fault_in__3}), .fault(w_cf1__fault));
    qkd_static_kv_drain_guard4 #(.MUT(0)) u_drain (.ck(ck), .rst_n(rst_n), .ctrl_idle_core({drain__ctrl_idle_core__0, drain__ctrl_idle_core__1, drain__ctrl_idle_core__2, drain__ctrl_idle_core__3}), .ring_idle_core({drain__ring_idle_core__0, drain__ring_idle_core__1, drain__ring_idle_core__2, drain__ring_idle_core__3}), .ctrl_idle_hbm({drain__ctrl_idle_hbm__0, drain__ctrl_idle_hbm__1, drain__ctrl_idle_hbm__2, drain__ctrl_idle_hbm__3}), .front_idle_hbm({drain__front_idle_hbm__0, drain__front_idle_hbm__1, drain__front_idle_hbm__2, drain__front_idle_hbm__3}), .ring_idle_hbm({drain__ring_idle_hbm__0, drain__ring_idle_hbm__1, drain__ring_idle_hbm__2, drain__ring_idle_hbm__3}), .ctrl_fault_core({drain__ctrl_fault_core__0, drain__ctrl_fault_core__1, drain__ctrl_fault_core__2, drain__ctrl_fault_core__3}), .ctrl_completion_fault_core({cf1__fault_in__0, cf1__fault_in__1, cf1__fault_in__2, cf1__fault_in__3}), .ctrl_intake_fault_core({drain__ctrl_intake_fault_core__0, drain__ctrl_intake_fault_core__1, drain__ctrl_intake_fault_core__2, drain__ctrl_intake_fault_core__3}), .ring_fault_core({drain__ring_fault_core__0, drain__ring_fault_core__1, drain__ring_fault_core__2, drain__ring_fault_core__3}), .ctrl_fault_hbm({drain__ctrl_fault_hbm__0, drain__ctrl_fault_hbm__1, drain__ctrl_fault_hbm__2, drain__ctrl_fault_hbm__3}), .ctrl_output_fault_hbm({drain__ctrl_output_fault_hbm__0, drain__ctrl_output_fault_hbm__1, drain__ctrl_output_fault_hbm__2, drain__ctrl_output_fault_hbm__3}), .ctrl_calendar_fault_hbm({drain__ctrl_calendar_fault_hbm__0, drain__ctrl_calendar_fault_hbm__1, drain__ctrl_calendar_fault_hbm__2, drain__ctrl_calendar_fault_hbm__3}), .ring_fault_hbm({drain__ring_fault_hbm__0, drain__ring_fault_hbm__1, drain__ring_fault_hbm__2, drain__ring_fault_hbm__3}), .front_fault_overflow_hbm({drain__front_fault_overflow_hbm__0, drain__front_fault_overflow_hbm__1, drain__front_fault_overflow_hbm__2, drain__front_fault_overflow_hbm__3}), .front_fault_go_hbm({drain__front_fault_go_hbm__0, drain__front_fault_go_hbm__1, drain__front_fault_go_hbm__2, drain__front_fault_go_hbm__3}), .front_hold_hbm({drain__front_hold_hbm__0, drain__front_hold_hbm__1, drain__front_hold_hbm__2, drain__front_hold_hbm__3}), .upstream_quiet(w_phase__idle_core[0:0]), .upstream_fault(w_phase__fault_core[0:0]), .drained(w_drain__drained), .fault(w_drain__fault));
    qkd_kv_front_cal #(.MUT(0)) u_fcal (.hck(hck), .rst_n(hrst_n), .cfg_we(w_bcdcf__sink_we[0:0]), .cfg_addr(w_bcdcf__sink_addr[7:0]), .cfg_data(w_bcdcf__sink_data[63:0]), .kgo_h(w_phase__kgo_h[0:0]), .vgo_h(w_phase__vgo_h[0:0]), .ctx_t(w_phase__ctx_t_h[13:0]), .blk_go(w_fcal__blk_go), .fault(w_fcal__fault));
    qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0), .PH0(0), .LDX(2)) u_lcal (.ck(ck), .rst_n(rst_n), .cfg_we(lcal__cfg_we), .cfg_addr(bcdcf__cfg_addr), .cfg_data(bcdcf__cfg_data), .kgo(lcal__kgo), .vgo(lcal__vgo), .ctx_t(lcal__ctx_t), .epoch(lcal__epoch), .layer(lcal__layer), .arm(w_lcal__arm), .l_epoch(w_lcal__l_epoch), .l_layer(w_lcal__l_layer), .l_put(w_lcal__l_put), .l_sector(w_lcal__l_sector), .r_put(w_lcal__r_put), .r_sector(w_lcal__r_sector), .r_epoch(w_lcal__r_epoch), .r_layer(w_lcal__r_layer), .fault(w_lcal__fault));
    qkd_static_kv_phase_launch #(.SAME_CLOCK(1), .PH0(0), .SAFE_LOW_U(200), .SAFE_HIGH_U(600), .META_HOLD_CORE(8), .MUT(0)) u_phase (.ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .ctrl_go(phase__ctrl_go), .kgo(lcal__kgo), .vgo(lcal__vgo), .ctx_t(lcal__ctx_t), .epoch(lcal__epoch), .layer(lcal__layer), .ctrl_go_h(w_phase__ctrl_go_h), .kgo_h(w_phase__kgo_h), .vgo_h(w_phase__vgo_h), .ctx_t_h(w_phase__ctx_t_h), .epoch_h(w_phase__epoch_h), .layer_h(w_phase__layer_h), .fault_core(w_phase__fault_core), .fault_hbm(w_phase__fault_hbm), .idle_core(w_phase__idle_core), .idle_hbm(w_phase__idle_hbm));
    qkd_static_kv_landing_seg #(.MUT(0), .HOP_MUT(0)) u_slg (.ck(ck), .rst_n(rst_n), .cfg_stack(slg__cfg_stack), .cfg_group(slg__cfg_group), .arm(w_lcal__arm[0:0]), .epoch(w_lcal__l_epoch[15:0]), .layer(w_lcal__l_layer[5:0]), .expected_put(w_lcal__l_put[3:0]), .expected_sector(w_lcal__l_sector[39:0]), .actual_valid({slg__actual_valid__0, slg__actual_valid__1, slg__actual_valid__2, slg__actual_valid__3}), .actual_sector({slg__actual_sector__0, slg__actual_sector__1, slg__actual_sector__2, slg__actual_sector__3}), .actual_epoch({slg__actual_epoch__0, slg__actual_epoch__1, slg__actual_epoch__2, slg__actual_epoch__3}), .actual_layer({slg__actual_layer__0, slg__actual_layer__1, slg__actual_layer__2, slg__actual_layer__3}), .actual_data({slg__actual_data__0, slg__actual_data__1, slg__actual_data__2, slg__actual_data__3}), .req_valid(kreq[0:0]), .req_t(kreq[14:1]), .req_v(kreq[15:15]), .req_epoch(kreq[31:16]), .req_layer(kreq[37:32]), .vreq_valid(vreq[0:0]), .vreq_t(vreq[14:1]), .rsp_valid(w_slg__rsp_valid), .rsp_data(w_slg__rsp_data), .rsp_t(w_slg__rsp_t), .rsp_v(w_slg__rsp_v), .rsp_epoch(w_slg__rsp_epoch), .rsp_layer(w_slg__rsp_layer), .fault(w_slg__fault));
    assign rsp = {w_slg__rsp_data, w_slg__rsp_epoch, w_slg__rsp_t, w_slg__rsp_v, w_slg__rsp_valid};
    assign krsp = {w_slg__rsp_layer, w_slg__rsp_epoch, w_slg__rsp_v, w_slg__rsp_t, w_slg__rsp_data, w_slg__rsp_valid};
    assign af__fault = w_af__fault;
    assign y__est__0_1 = x__est[0:0];
    assign y__tok = x__tok;
    assign y__tep = x__tep;
    assign o_pc0 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[9:0], w_lcal__r_put[0:0], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[0:0], w_bcdc0__sink_we, w_bcdc0__sink_seal, w_bcdc0__sink_data, w_bcdc0__sink_addr[4:0]};
    assign o_pc1 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[19:10], w_lcal__r_put[1:1], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[1:1], w_bcdc1__sink_we, w_bcdc1__sink_seal, w_bcdc1__sink_data, w_bcdc1__sink_addr[4:0]};
    assign o_pc2 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[29:20], w_lcal__r_put[2:2], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[2:2], w_bcdc2__sink_we, w_bcdc2__sink_seal, w_bcdc2__sink_data, w_bcdc2__sink_addr[4:0]};
    assign o_pc3 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[39:30], w_lcal__r_put[3:3], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[3:3], w_bcdc3__sink_we, w_bcdc3__sink_seal, w_bcdc3__sink_data, w_bcdc3__sink_addr[4:0]};
    assign o_dn = {i_ctl[193:183], i_ctl[270:194], i_ctl[182:0]};
    assign o_ctl = {i_up[125:0], {w_drain__fault, w_drain__drained, w_cf1__fault, w_bcdcf__fault_hbm, w_bcdcf__fault_core, w_bcdcf__applied_hbm, w_bcdc3__fault_hbm, w_bcdc3__fault_core, w_bcdc3__applied_hbm, w_bcdc2__fault_hbm, w_bcdc2__fault_core, w_bcdc2__applied_hbm, w_bcdc1__fault_hbm, w_bcdc1__fault_core, w_bcdc1__applied_hbm, w_bcdc0__fault_hbm, w_bcdc0__fault_core, w_bcdc0__applied_hbm}};
endmodule

module qkd_kvs_grp_h_l2 (
    input wire ck,
    input wire rst_n,
    input wire [0:0] afk,
    input wire [0:0] afv,
    input wire hck,
    input wire hrst_n,
    input wire [1:0] slg__cfg_stack,
    input wire [2:0] slg__cfg_group,
    input wire [37:0] kreq,
    input wire [14:0] vreq,
    input wire [12:0] x__est,
    input wire [17:0] x__tok,
    input wire [15:0] x__tep,
    output wire [1055:0] rsp,
    output wire [1061:0] krsp,
    output wire [0:0] af__fault,
    output wire [0:0] y__est__0_1,
    output wire [17:0] y__tok,
    output wire [15:0] y__tep,
    input wire [270:0] i_ctl,
    input wire [304:0] i_pc0,
    input wire [304:0] i_pc1,
    input wire [304:0] i_pc2,
    input wire [304:0] i_pc3,
    output wire [127:0] o_pc0,
    output wire [127:0] o_pc1,
    output wire [127:0] o_pc2,
    output wire [127:0] o_pc3,
    output wire [270:0] o_dn,
    output wire [143:0] o_ctl
);
    wire [7:0] bcdc0__cfg_addr = i_ctl[7:0];
    wire [63:0] bcdc0__cfg_data = i_ctl[71:8];
    wire [0:0] bcdc0__cfg_last = i_ctl[183:183];
    wire [0:0] bcdc1__cfg_last = i_ctl[185:185];
    wire [0:0] bcdc2__cfg_last = i_ctl[187:187];
    wire [0:0] bcdc3__cfg_last = i_ctl[189:189];
    wire [0:0] bcdc0__cfg_we = i_ctl[184:184];
    wire [0:0] bcdc1__cfg_we = i_ctl[186:186];
    wire [0:0] bcdc2__cfg_we = i_ctl[188:188];
    wire [0:0] bcdc3__cfg_we = i_ctl[190:190];
    wire [0:0] bcdcf__cfg_last = i_ctl[191:191];
    wire [0:0] bcdcf__cfg_we = i_ctl[192:192];
    wire [7:0] bcdcf__cfg_addr = i_ctl[79:72];
    wire [63:0] bcdcf__cfg_data = i_ctl[143:80];
    wire [0:0] lcal__cfg_we = i_ctl[193:193];
    wire [0:0] phase__ctrl_go = i_ctl[182:182];
    wire [13:0] lcal__ctx_t = i_ctl[157:144];
    wire [15:0] lcal__epoch = i_ctl[173:158];
    wire [0:0] lcal__kgo = i_ctl[174:174];
    wire [5:0] lcal__layer = i_ctl[180:175];
    wire [0:0] lcal__vgo = i_ctl[181:181];
    wire [255:0] slg__actual_data__3 = i_pc0[255:0];
    wire [15:0] slg__actual_epoch__3 = i_pc0[271:256];
    wire [5:0] slg__actual_layer__3 = i_pc0[277:272];
    wire [9:0] slg__actual_sector__3 = i_pc0[287:278];
    wire [0:0] slg__actual_valid__3 = i_pc0[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__3 = i_pc0[289:289];
    wire [0:0] cf1__fault_in__3 = i_pc0[290:290];
    wire [0:0] drain__ctrl_fault_core__3 = i_pc0[291:291];
    wire [0:0] drain__ctrl_fault_hbm__3 = i_pc0[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__3 = i_pc0[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__3 = i_pc0[294:294];
    wire [0:0] drain__front_fault_go_hbm__3 = i_pc0[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__3 = i_pc0[296:296];
    wire [0:0] drain__front_hold_hbm__3 = i_pc0[297:297];
    wire [0:0] drain__front_idle_hbm__3 = i_pc0[298:298];
    wire [0:0] drain__ctrl_idle_core__3 = i_pc0[299:299];
    wire [0:0] drain__ctrl_idle_hbm__3 = i_pc0[300:300];
    wire [0:0] drain__ring_fault_core__3 = i_pc0[301:301];
    wire [0:0] drain__ring_fault_hbm__3 = i_pc0[302:302];
    wire [0:0] drain__ring_idle_core__3 = i_pc0[303:303];
    wire [0:0] drain__ring_idle_hbm__3 = i_pc0[304:304];
    wire [255:0] slg__actual_data__2 = i_pc1[255:0];
    wire [15:0] slg__actual_epoch__2 = i_pc1[271:256];
    wire [5:0] slg__actual_layer__2 = i_pc1[277:272];
    wire [9:0] slg__actual_sector__2 = i_pc1[287:278];
    wire [0:0] slg__actual_valid__2 = i_pc1[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__2 = i_pc1[289:289];
    wire [0:0] cf1__fault_in__2 = i_pc1[290:290];
    wire [0:0] drain__ctrl_fault_core__2 = i_pc1[291:291];
    wire [0:0] drain__ctrl_fault_hbm__2 = i_pc1[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__2 = i_pc1[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__2 = i_pc1[294:294];
    wire [0:0] drain__front_fault_go_hbm__2 = i_pc1[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__2 = i_pc1[296:296];
    wire [0:0] drain__front_hold_hbm__2 = i_pc1[297:297];
    wire [0:0] drain__front_idle_hbm__2 = i_pc1[298:298];
    wire [0:0] drain__ctrl_idle_core__2 = i_pc1[299:299];
    wire [0:0] drain__ctrl_idle_hbm__2 = i_pc1[300:300];
    wire [0:0] drain__ring_fault_core__2 = i_pc1[301:301];
    wire [0:0] drain__ring_fault_hbm__2 = i_pc1[302:302];
    wire [0:0] drain__ring_idle_core__2 = i_pc1[303:303];
    wire [0:0] drain__ring_idle_hbm__2 = i_pc1[304:304];
    wire [255:0] slg__actual_data__1 = i_pc2[255:0];
    wire [15:0] slg__actual_epoch__1 = i_pc2[271:256];
    wire [5:0] slg__actual_layer__1 = i_pc2[277:272];
    wire [9:0] slg__actual_sector__1 = i_pc2[287:278];
    wire [0:0] slg__actual_valid__1 = i_pc2[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__1 = i_pc2[289:289];
    wire [0:0] cf1__fault_in__1 = i_pc2[290:290];
    wire [0:0] drain__ctrl_fault_core__1 = i_pc2[291:291];
    wire [0:0] drain__ctrl_fault_hbm__1 = i_pc2[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__1 = i_pc2[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__1 = i_pc2[294:294];
    wire [0:0] drain__front_fault_go_hbm__1 = i_pc2[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__1 = i_pc2[296:296];
    wire [0:0] drain__front_hold_hbm__1 = i_pc2[297:297];
    wire [0:0] drain__front_idle_hbm__1 = i_pc2[298:298];
    wire [0:0] drain__ctrl_idle_core__1 = i_pc2[299:299];
    wire [0:0] drain__ctrl_idle_hbm__1 = i_pc2[300:300];
    wire [0:0] drain__ring_fault_core__1 = i_pc2[301:301];
    wire [0:0] drain__ring_fault_hbm__1 = i_pc2[302:302];
    wire [0:0] drain__ring_idle_core__1 = i_pc2[303:303];
    wire [0:0] drain__ring_idle_hbm__1 = i_pc2[304:304];
    wire [255:0] slg__actual_data__0 = i_pc3[255:0];
    wire [15:0] slg__actual_epoch__0 = i_pc3[271:256];
    wire [5:0] slg__actual_layer__0 = i_pc3[277:272];
    wire [9:0] slg__actual_sector__0 = i_pc3[287:278];
    wire [0:0] slg__actual_valid__0 = i_pc3[288:288];
    wire [0:0] drain__ctrl_calendar_fault_hbm__0 = i_pc3[289:289];
    wire [0:0] cf1__fault_in__0 = i_pc3[290:290];
    wire [0:0] drain__ctrl_fault_core__0 = i_pc3[291:291];
    wire [0:0] drain__ctrl_fault_hbm__0 = i_pc3[292:292];
    wire [0:0] drain__ctrl_intake_fault_core__0 = i_pc3[293:293];
    wire [0:0] drain__ctrl_output_fault_hbm__0 = i_pc3[294:294];
    wire [0:0] drain__front_fault_go_hbm__0 = i_pc3[295:295];
    wire [0:0] drain__front_fault_overflow_hbm__0 = i_pc3[296:296];
    wire [0:0] drain__front_hold_hbm__0 = i_pc3[297:297];
    wire [0:0] drain__front_idle_hbm__0 = i_pc3[298:298];
    wire [0:0] drain__ctrl_idle_core__0 = i_pc3[299:299];
    wire [0:0] drain__ctrl_idle_hbm__0 = i_pc3[300:300];
    wire [0:0] drain__ring_fault_core__0 = i_pc3[301:301];
    wire [0:0] drain__ring_fault_hbm__0 = i_pc3[302:302];
    wire [0:0] drain__ring_idle_core__0 = i_pc3[303:303];
    wire [0:0] drain__ring_idle_hbm__0 = i_pc3[304:304];
    wire [0:0] w_af__fault;
    wire [0:0] w_bcdc0__sink_we;
    wire [7:0] w_bcdc0__sink_addr;
    wire [63:0] w_bcdc0__sink_data;
    wire [0:0] w_bcdc0__sink_seal;
    wire [0:0] w_bcdc0__applied_hbm;
    wire [0:0] w_bcdc0__fault_core;
    wire [0:0] w_bcdc0__fault_hbm;
    wire [0:0] w_bcdc1__sink_we;
    wire [7:0] w_bcdc1__sink_addr;
    wire [63:0] w_bcdc1__sink_data;
    wire [0:0] w_bcdc1__sink_seal;
    wire [0:0] w_bcdc1__applied_hbm;
    wire [0:0] w_bcdc1__fault_core;
    wire [0:0] w_bcdc1__fault_hbm;
    wire [0:0] w_bcdc2__sink_we;
    wire [7:0] w_bcdc2__sink_addr;
    wire [63:0] w_bcdc2__sink_data;
    wire [0:0] w_bcdc2__sink_seal;
    wire [0:0] w_bcdc2__applied_hbm;
    wire [0:0] w_bcdc2__fault_core;
    wire [0:0] w_bcdc2__fault_hbm;
    wire [0:0] w_bcdc3__sink_we;
    wire [7:0] w_bcdc3__sink_addr;
    wire [63:0] w_bcdc3__sink_data;
    wire [0:0] w_bcdc3__sink_seal;
    wire [0:0] w_bcdc3__applied_hbm;
    wire [0:0] w_bcdc3__fault_core;
    wire [0:0] w_bcdc3__fault_hbm;
    wire [0:0] w_bcdcf__sink_we;
    wire [7:0] w_bcdcf__sink_addr;
    wire [63:0] w_bcdcf__sink_data;
    wire [0:0] w_bcdcf__sink_seal;
    wire [0:0] w_bcdcf__applied_hbm;
    wire [0:0] w_bcdcf__fault_core;
    wire [0:0] w_bcdcf__fault_hbm;
    wire [0:0] w_cf1__fault;
    wire [0:0] w_drain__drained;
    wire [0:0] w_drain__fault;
    wire [3:0] w_fcal__blk_go;
    wire [0:0] w_fcal__fault;
    wire [0:0] w_lcal__arm;
    wire [15:0] w_lcal__l_epoch;
    wire [5:0] w_lcal__l_layer;
    wire [3:0] w_lcal__l_put;
    wire [39:0] w_lcal__l_sector;
    wire [3:0] w_lcal__r_put;
    wire [39:0] w_lcal__r_sector;
    wire [15:0] w_lcal__r_epoch;
    wire [5:0] w_lcal__r_layer;
    wire [0:0] w_lcal__fault;
    wire [0:0] w_phase__ctrl_go_h;
    wire [0:0] w_phase__kgo_h;
    wire [0:0] w_phase__vgo_h;
    wire [13:0] w_phase__ctx_t_h;
    wire [15:0] w_phase__epoch_h;
    wire [5:0] w_phase__layer_h;
    wire [0:0] w_phase__fault_core;
    wire [0:0] w_phase__fault_hbm;
    wire [0:0] w_phase__idle_core;
    wire [0:0] w_phase__idle_hbm;
    wire [0:0] w_slg__rsp_valid;
    wire [1023:0] w_slg__rsp_data;
    wire [13:0] w_slg__rsp_t;
    wire [0:0] w_slg__rsp_v;
    wire [15:0] w_slg__rsp_epoch;
    wire [5:0] w_slg__rsp_layer;
    wire [0:0] w_slg__fault;
    qkd_kv_cfault_node #(.R(2), .STAGES(1), .MUT(0)) u_af (.ck(ck), .rst_n(rst_n), .fault_in({afv, afk}), .fault(w_af__fault));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc0 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc0__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc0__cfg_last), .sink_we(w_bcdc0__sink_we), .sink_addr(w_bcdc0__sink_addr), .sink_data(w_bcdc0__sink_data), .sink_seal(w_bcdc0__sink_seal), .applied_hbm(w_bcdc0__applied_hbm), .fault_core(w_bcdc0__fault_core), .fault_hbm(w_bcdc0__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc1 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc1__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc1__cfg_last), .sink_we(w_bcdc1__sink_we), .sink_addr(w_bcdc1__sink_addr), .sink_data(w_bcdc1__sink_data), .sink_seal(w_bcdc1__sink_seal), .applied_hbm(w_bcdc1__applied_hbm), .fault_core(w_bcdc1__fault_core), .fault_hbm(w_bcdc1__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc2 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc2__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc2__cfg_last), .sink_we(w_bcdc2__sink_we), .sink_addr(w_bcdc2__sink_addr), .sink_data(w_bcdc2__sink_data), .sink_seal(w_bcdc2__sink_seal), .applied_hbm(w_bcdc2__applied_hbm), .fault_core(w_bcdc2__fault_core), .fault_hbm(w_bcdc2__fault_hbm));
    qkd_static_kv_boot_cdc_ctx #(.HAS_SEAL(1), .MUT(0)) u_bcdc3 (.ctx_h(w_phase__ctx_t_h[13:0]), .ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdc3__cfg_we), .cfg_addr(bcdc0__cfg_addr), .cfg_data(bcdc0__cfg_data), .cfg_last(bcdc3__cfg_last), .sink_we(w_bcdc3__sink_we), .sink_addr(w_bcdc3__sink_addr), .sink_data(w_bcdc3__sink_data), .sink_seal(w_bcdc3__sink_seal), .applied_hbm(w_bcdc3__applied_hbm), .fault_core(w_bcdc3__fault_core), .fault_hbm(w_bcdc3__fault_hbm));
    qkd_static_kv_boot_cdc #(.HAS_SEAL(0), .MUT(0)) u_bcdcf (.ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .cfg_we(bcdcf__cfg_we), .cfg_addr(bcdcf__cfg_addr), .cfg_data(bcdcf__cfg_data), .cfg_last(bcdcf__cfg_last), .sink_we(w_bcdcf__sink_we), .sink_addr(w_bcdcf__sink_addr), .sink_data(w_bcdcf__sink_data), .sink_seal(w_bcdcf__sink_seal), .applied_hbm(w_bcdcf__applied_hbm), .fault_core(w_bcdcf__fault_core), .fault_hbm(w_bcdcf__fault_hbm));
    qkd_kv_cfault_node #(.R(4), .STAGES(1), .MUT(0)) u_cf1 (.ck(ck), .rst_n(rst_n), .fault_in({cf1__fault_in__0, cf1__fault_in__1, cf1__fault_in__2, cf1__fault_in__3}), .fault(w_cf1__fault));
    qkd_static_kv_drain_guard4 #(.MUT(0)) u_drain (.ck(ck), .rst_n(rst_n), .ctrl_idle_core({drain__ctrl_idle_core__0, drain__ctrl_idle_core__1, drain__ctrl_idle_core__2, drain__ctrl_idle_core__3}), .ring_idle_core({drain__ring_idle_core__0, drain__ring_idle_core__1, drain__ring_idle_core__2, drain__ring_idle_core__3}), .ctrl_idle_hbm({drain__ctrl_idle_hbm__0, drain__ctrl_idle_hbm__1, drain__ctrl_idle_hbm__2, drain__ctrl_idle_hbm__3}), .front_idle_hbm({drain__front_idle_hbm__0, drain__front_idle_hbm__1, drain__front_idle_hbm__2, drain__front_idle_hbm__3}), .ring_idle_hbm({drain__ring_idle_hbm__0, drain__ring_idle_hbm__1, drain__ring_idle_hbm__2, drain__ring_idle_hbm__3}), .ctrl_fault_core({drain__ctrl_fault_core__0, drain__ctrl_fault_core__1, drain__ctrl_fault_core__2, drain__ctrl_fault_core__3}), .ctrl_completion_fault_core({cf1__fault_in__0, cf1__fault_in__1, cf1__fault_in__2, cf1__fault_in__3}), .ctrl_intake_fault_core({drain__ctrl_intake_fault_core__0, drain__ctrl_intake_fault_core__1, drain__ctrl_intake_fault_core__2, drain__ctrl_intake_fault_core__3}), .ring_fault_core({drain__ring_fault_core__0, drain__ring_fault_core__1, drain__ring_fault_core__2, drain__ring_fault_core__3}), .ctrl_fault_hbm({drain__ctrl_fault_hbm__0, drain__ctrl_fault_hbm__1, drain__ctrl_fault_hbm__2, drain__ctrl_fault_hbm__3}), .ctrl_output_fault_hbm({drain__ctrl_output_fault_hbm__0, drain__ctrl_output_fault_hbm__1, drain__ctrl_output_fault_hbm__2, drain__ctrl_output_fault_hbm__3}), .ctrl_calendar_fault_hbm({drain__ctrl_calendar_fault_hbm__0, drain__ctrl_calendar_fault_hbm__1, drain__ctrl_calendar_fault_hbm__2, drain__ctrl_calendar_fault_hbm__3}), .ring_fault_hbm({drain__ring_fault_hbm__0, drain__ring_fault_hbm__1, drain__ring_fault_hbm__2, drain__ring_fault_hbm__3}), .front_fault_overflow_hbm({drain__front_fault_overflow_hbm__0, drain__front_fault_overflow_hbm__1, drain__front_fault_overflow_hbm__2, drain__front_fault_overflow_hbm__3}), .front_fault_go_hbm({drain__front_fault_go_hbm__0, drain__front_fault_go_hbm__1, drain__front_fault_go_hbm__2, drain__front_fault_go_hbm__3}), .front_hold_hbm({drain__front_hold_hbm__0, drain__front_hold_hbm__1, drain__front_hold_hbm__2, drain__front_hold_hbm__3}), .upstream_quiet(w_phase__idle_core[0:0]), .upstream_fault(w_phase__fault_core[0:0]), .drained(w_drain__drained), .fault(w_drain__fault));
    qkd_kv_front_cal #(.MUT(0)) u_fcal (.hck(hck), .rst_n(hrst_n), .cfg_we(w_bcdcf__sink_we[0:0]), .cfg_addr(w_bcdcf__sink_addr[7:0]), .cfg_data(w_bcdcf__sink_data[63:0]), .kgo_h(w_phase__kgo_h[0:0]), .vgo_h(w_phase__vgo_h[0:0]), .ctx_t(w_phase__ctx_t_h[13:0]), .blk_go(w_fcal__blk_go), .fault(w_fcal__fault));
    qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0), .PH0(0), .LDX(2)) u_lcal (.ck(ck), .rst_n(rst_n), .cfg_we(lcal__cfg_we), .cfg_addr(bcdcf__cfg_addr), .cfg_data(bcdcf__cfg_data), .kgo(lcal__kgo), .vgo(lcal__vgo), .ctx_t(lcal__ctx_t), .epoch(lcal__epoch), .layer(lcal__layer), .arm(w_lcal__arm), .l_epoch(w_lcal__l_epoch), .l_layer(w_lcal__l_layer), .l_put(w_lcal__l_put), .l_sector(w_lcal__l_sector), .r_put(w_lcal__r_put), .r_sector(w_lcal__r_sector), .r_epoch(w_lcal__r_epoch), .r_layer(w_lcal__r_layer), .fault(w_lcal__fault));
    qkd_static_kv_phase_launch #(.SAME_CLOCK(1), .PH0(0), .SAFE_LOW_U(200), .SAFE_HIGH_U(600), .META_HOLD_CORE(8), .MUT(0)) u_phase (.ck(ck), .rst_n(rst_n), .hck(hck), .hrst_n(hrst_n), .ctrl_go(phase__ctrl_go), .kgo(lcal__kgo), .vgo(lcal__vgo), .ctx_t(lcal__ctx_t), .epoch(lcal__epoch), .layer(lcal__layer), .ctrl_go_h(w_phase__ctrl_go_h), .kgo_h(w_phase__kgo_h), .vgo_h(w_phase__vgo_h), .ctx_t_h(w_phase__ctx_t_h), .epoch_h(w_phase__epoch_h), .layer_h(w_phase__layer_h), .fault_core(w_phase__fault_core), .fault_hbm(w_phase__fault_hbm), .idle_core(w_phase__idle_core), .idle_hbm(w_phase__idle_hbm));
    qkd_static_kv_landing_seg #(.MUT(0), .HOP_MUT(0)) u_slg (.ck(ck), .rst_n(rst_n), .cfg_stack(slg__cfg_stack), .cfg_group(slg__cfg_group), .arm(w_lcal__arm[0:0]), .epoch(w_lcal__l_epoch[15:0]), .layer(w_lcal__l_layer[5:0]), .expected_put(w_lcal__l_put[3:0]), .expected_sector(w_lcal__l_sector[39:0]), .actual_valid({slg__actual_valid__0, slg__actual_valid__1, slg__actual_valid__2, slg__actual_valid__3}), .actual_sector({slg__actual_sector__0, slg__actual_sector__1, slg__actual_sector__2, slg__actual_sector__3}), .actual_epoch({slg__actual_epoch__0, slg__actual_epoch__1, slg__actual_epoch__2, slg__actual_epoch__3}), .actual_layer({slg__actual_layer__0, slg__actual_layer__1, slg__actual_layer__2, slg__actual_layer__3}), .actual_data({slg__actual_data__0, slg__actual_data__1, slg__actual_data__2, slg__actual_data__3}), .req_valid(kreq[0:0]), .req_t(kreq[14:1]), .req_v(kreq[15:15]), .req_epoch(kreq[31:16]), .req_layer(kreq[37:32]), .vreq_valid(vreq[0:0]), .vreq_t(vreq[14:1]), .rsp_valid(w_slg__rsp_valid), .rsp_data(w_slg__rsp_data), .rsp_t(w_slg__rsp_t), .rsp_v(w_slg__rsp_v), .rsp_epoch(w_slg__rsp_epoch), .rsp_layer(w_slg__rsp_layer), .fault(w_slg__fault));
    assign rsp = {w_slg__rsp_data, w_slg__rsp_epoch, w_slg__rsp_t, w_slg__rsp_v, w_slg__rsp_valid};
    assign krsp = {w_slg__rsp_layer, w_slg__rsp_epoch, w_slg__rsp_v, w_slg__rsp_t, w_slg__rsp_data, w_slg__rsp_valid};
    assign af__fault = w_af__fault;
    assign y__est__0_1 = x__est[0:0];
    assign y__tok = x__tok;
    assign y__tep = x__tep;
    assign o_pc0 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[9:0], w_lcal__r_put[0:0], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[0:0], w_bcdc0__sink_we, w_bcdc0__sink_seal, w_bcdc0__sink_data, w_bcdc0__sink_addr[4:0]};
    assign o_pc1 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[19:10], w_lcal__r_put[1:1], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[1:1], w_bcdc1__sink_we, w_bcdc1__sink_seal, w_bcdc1__sink_data, w_bcdc1__sink_addr[4:0]};
    assign o_pc2 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[29:20], w_lcal__r_put[2:2], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[2:2], w_bcdc2__sink_we, w_bcdc2__sink_seal, w_bcdc2__sink_data, w_bcdc2__sink_addr[4:0]};
    assign o_pc3 = {w_phase__layer_h, w_phase__epoch_h, w_phase__ctrl_go_h, w_lcal__r_sector[39:30], w_lcal__r_put[3:3], w_lcal__r_layer, w_lcal__r_epoch, w_fcal__blk_go[3:3], w_bcdc3__sink_we, w_bcdc3__sink_seal, w_bcdc3__sink_data, w_bcdc3__sink_addr[4:0]};
    assign o_dn = {i_ctl[193:183], i_ctl[270:194], i_ctl[182:0]};
    assign o_ctl = {8{{w_drain__fault, w_drain__drained, w_cf1__fault, w_bcdcf__fault_hbm, w_bcdcf__fault_core, w_bcdcf__applied_hbm, w_bcdc3__fault_hbm, w_bcdc3__fault_core, w_bcdc3__applied_hbm, w_bcdc2__fault_hbm, w_bcdc2__fault_core, w_bcdc2__applied_hbm, w_bcdc1__fault_hbm, w_bcdc1__fault_core, w_bcdc1__applied_hbm, w_bcdc0__fault_hbm, w_bcdc0__fault_core, w_bcdc0__applied_hbm}}};
endmodule

module qkd_kvs_grp_r2c_l2 (
    input wire ck,
    input wire rst_n,
    input wire [0:0] afk,
    input wire [0:0] afv,
    input wire [0:0] afu,
    input wire hck,
    input wire hrst_n,
    input wire [1:0] slg__cfg_stack,
    input wire [2:0] slg__cfg_group,
    input wire [37:0] kreq,
    input wire [14:0] vreq,
    input wire [12:0] x__est,
    input wire [17:0] x__tok,
    input wire [15:0] x__tep,
    output wire [1055:0] rsp,
    output wire [1061:0] krsp,
    output wire [0:0] af__fault,
    output wire [0:0] y__est__0_1,
    output wire [17:0] y__tok,
    output wire [15:0] y__tep,
    input wire [270:0] i_ctl,
    input wire [304:0] i_pc0,
    input wire [304:0] i_pc1,
    input wire [304:0] i_pc2,
    input wire [304:0] i_pc3,
    output wire [127:0] o_pc0,
    output wire [127:0] o_pc1,
    output wire [127:0] o_pc2,
    output wire [127:0] o_pc3,
    output wire [270:0] o_dn,
    input wire [143:0] i_up,
    output wire [143:0] o_ctl
);
    localparam LW = 194;                 // locally used i_ctl bits [193:0]
    localparam NT = 8;                   // taps: delay 4 * t, t = 7 - depth (0..7)
    localparam DL = 4 * (NT - 1);        // 28 delay stages
    localparam NC = 8;                   // tap-select replicas (<= 25 mux loads each)
    // ---- fan chain: entry face flop, two relays, rotated exit face flop
    reg [270:0] q0, r1, r2, dn_q;
    always @(posedge ck) begin
        q0 <= i_ctl;
        r1 <= q0;
        r2 <= r1;
`ifdef KVS_GRP_R2_MUT1
        dn_q <= {r1[193:183], r1[270:194], r1[182:0]};              // MUT 1: one relay skipped (3-edge hop)
`else
        dn_q <= {r2[193:183], r2[270:194], r2[182:0]};
`endif
    end
    assign o_dn = dn_q;
    // ---- local view: uniform age, delay 4 * (7 - depth)
    reg [LW-1:0] dl [0:DL-1];
    integer k;
    always @(posedge ck) begin
        dl[0] <= q0[LW-1:0];
        for (k = 1; k < DL; k = k + 1) dl[k] <= dl[k-1];
    end
    function [2:0] tap_of;               // slg index n -> t = 7 - depth
        input [2:0] n;
        case (n)
            3'd7: tap_of = 3'd7;  3'd6: tap_of = 3'd6;  3'd3: tap_of = 3'd5;  3'd2: tap_of = 3'd4;
            3'd1: tap_of = 3'd3;  3'd0: tap_of = 3'd2;  3'd5: tap_of = 3'd1;  default: tap_of = 3'd0;
        endcase
    endfunction
    wire [2:0] tap_w = tap_of(slg__cfg_group);
    (* keep *) reg [NT-1:0] sel_q [0:NC-1];   // kept one-hot copies of the (static) strap decode
    integer c;
    always @(posedge ck)
        for (c = 0; c < NC; c = c + 1)
`ifdef KVS_GRP_R2_MUT2
            sel_q[c] <= {{(NT-1){1'b0}}, 1'b1} << ((tap_w == 3'd7) ? 3'd6 : tap_w + 3'd1);   // MUT 2: tap one hop (4 edges) late
`else
            sel_q[c] <= {{(NT-1){1'b0}}, 1'b1} << tap_w;
`endif
    wire [LW-1:0] tap [0:NT-1];
    assign tap[0] = q0[LW-1:0];
    genvar t, b;
    generate
        for (t = 1; t < NT; t = t + 1) begin : g_tap
            assign tap[t] = dl[4 * t - 1];
        end
    endgenerate
    wire [LW-1:0] lv;
    generate
        for (b = 0; b < LW; b = b + 1) begin : g_lv
            wire [NT-1:0] s = sel_q[b % NC];
            wire [NT-1:0] v;
            for (t = 0; t < NT; t = t + 1) begin : g_v
                assign v[t] = tap[t][b];
            end
            assign lv[b] = |(s & v);
        end
    endgenerate
    // ---- cf1 fault inputs: entry flop at the i_pc<q> face + one relay
    reg [3:0] f0, f1;
    always @(posedge ck) begin
        f0 <= {i_pc3[290], i_pc2[290], i_pc1[290], i_pc0[290]};
`ifdef KVS_GRP_R2_MUT3
        f1 <= {i_pc3[290], i_pc2[290], i_pc1[290], i_pc0[290]};     // MUT 3: cf1 fault entry flop bypassed
`else
        f1 <= f0;
`endif
    end
    wire [304:0] c_pc0 = {i_pc0[304:291], f1[0], i_pc0[289:0]};
    wire [304:0] c_pc1 = {i_pc1[304:291], f1[1], i_pc1[289:0]};
    wire [304:0] c_pc2 = {i_pc2[304:291], f1[2], i_pc2[289:0]};
    wire [304:0] c_pc3 = {i_pc3[304:291], f1[3], i_pc3[289:0]};
    // ---- the release tile, unchanged
    wire [270:0] c_dn;
    wire [143:0] c_ctl;
    wire [0:0] c_yest;
    wire [17:0] c_ytok;
    wire [15:0] c_ytep;
    qkd_kvs_grp_l2 u_core (.ck(ck), .rst_n(rst_n), .afk(afk), .afv(afv), .afu(afu), .hck(hck), .hrst_n(hrst_n),
        .slg__cfg_stack(slg__cfg_stack), .slg__cfg_group(slg__cfg_group), .kreq(kreq), .vreq(vreq),
        .x__est(x__est), .x__tok(x__tok), .x__tep(x__tep), .rsp(rsp), .krsp(krsp), .af__fault(af__fault),
        .y__est__0_1(c_yest), .y__tok(c_ytok), .y__tep(c_ytep), .i_ctl({q0[270:LW], lv}),
        .i_pc0(c_pc0), .i_pc1(c_pc1), .i_pc2(c_pc2), .i_pc3(c_pc3), .o_pc0(o_pc0), .o_pc1(o_pc1), .o_pc2(o_pc2),
        .o_pc3(o_pc3), .o_dn(c_dn), .i_up(144'd0), .o_ctl(c_ctl));
    // ---- gather: pass word 4 edges per hop, own status 3 edges
    reg [125:0] u0, u1, u2, up_q;
    reg [17:0] o1, o2, own_q;
    always @(posedge ck) begin
        u0 <= i_up[125:0];
        u1 <= u0;
        u2 <= u1;
`ifdef KVS_GRP_R2_MUT4
        up_q <= {u2[125:2], u2[0], u2[1]};                            // MUT 4: gather pass bits 0 / 1 swapped
`else
        up_q <= u2;
`endif
        o1 <= c_ctl[17:0];
        o2 <= o1;
        own_q <= o2;
    end
    assign o_ctl = {up_q, own_q};
    // ---- EST / token pass words: entry + exit flop (W face, beside each other)
    reg [34:0] xe0, xe1;
    always @(posedge ck) begin
        xe0 <= {x__tep, x__tok, x__est[0]};
        xe1 <= xe0;
    end
    assign {y__tep, y__tok, y__est__0_1} = xe1;
endmodule

module qkd_kvs_grp_h_r2c_l2 (
    input wire ck,
    input wire rst_n,
    input wire [0:0] afk,
    input wire [0:0] afv,
    input wire hck,
    input wire hrst_n,
    input wire [1:0] slg__cfg_stack,
    input wire [2:0] slg__cfg_group,
    input wire [37:0] kreq,
    input wire [14:0] vreq,
    input wire [12:0] x__est,
    input wire [17:0] x__tok,
    input wire [15:0] x__tep,
    output wire [1055:0] rsp,
    output wire [1061:0] krsp,
    output wire [0:0] af__fault,
    output wire [0:0] y__est__0_1,
    output wire [0:0] y__est__0_1_b,    // CODEX-PICKUP-KV 11-01 HHP joint event: parallel EST copy (same edge)
    output wire [17:0] y__tok,
    output wire [15:0] y__tep,
    input wire [270:0] i_ctl,
    input wire [304:0] i_pc0,
    input wire [304:0] i_pc1,
    input wire [304:0] i_pc2,
    input wire [304:0] i_pc3,
    output wire [127:0] o_pc0,
    output wire [127:0] o_pc1,
    output wire [127:0] o_pc2,
    output wire [127:0] o_pc3,
    output wire [270:0] o_dn,
    output wire [143:0] o_ctl
);
    reg [270:0] q0, dn_q;
    always @(posedge ck) begin
        q0 <= i_ctl;
`ifdef KVS_GRP_R2_MUT1
        dn_q <= {i_ctl[193:183], i_ctl[270:194], i_ctl[182:0]};       // MUT 1: o_dn entry flop bypassed
`else
        dn_q <= {q0[193:183], q0[270:194], q0[182:0]};
`endif
    end
    assign o_dn = dn_q;
    reg [3:0] f0, f1;
    always @(posedge ck) begin
        f0 <= {i_pc3[290], i_pc2[290], i_pc1[290], i_pc0[290]};
`ifdef KVS_GRP_R2_MUT3
        f1 <= {i_pc3[290], i_pc2[290], i_pc1[290], i_pc0[290]};
`else
        f1 <= f0;
`endif
    end
    wire [304:0] c_pc0 = {i_pc0[304:291], f1[0], i_pc0[289:0]};
    wire [304:0] c_pc1 = {i_pc1[304:291], f1[1], i_pc1[289:0]};
    wire [304:0] c_pc2 = {i_pc2[304:291], f1[2], i_pc2[289:0]};
    wire [304:0] c_pc3 = {i_pc3[304:291], f1[3], i_pc3[289:0]};
    wire [270:0] c_dn;
    wire [143:0] c_ctl;
    wire [0:0] c_yest;
    wire [17:0] c_ytok;
    wire [15:0] c_ytep;
    qkd_kvs_grp_h_l2 u_core (.ck(ck), .rst_n(rst_n), .afk(afk), .afv(afv), .hck(hck), .hrst_n(hrst_n),
        .slg__cfg_stack(slg__cfg_stack), .slg__cfg_group(slg__cfg_group), .kreq(kreq), .vreq(vreq),
        .x__est(x__est), .x__tok(x__tok), .x__tep(x__tep), .rsp(rsp), .krsp(krsp), .af__fault(af__fault),
        .y__est__0_1(c_yest), .y__tok(c_ytok), .y__tep(c_ytep),
`ifdef KVS_GRP_R2_MUT2
        .i_ctl(i_ctl),                                                  // MUT 2: local view one edge early
`else
        .i_ctl(q0),
`endif
        .i_pc0(c_pc0), .i_pc1(c_pc1), .i_pc2(c_pc2), .i_pc3(c_pc3), .o_pc0(o_pc0), .o_pc1(o_pc1), .o_pc2(o_pc2),
        .o_pc3(o_pc3), .o_dn(c_dn), .o_ctl(c_ctl));
    // own status (the release tile repeats it 8 times): 3 edges, one kept chain, 8 exit copies at the N face
    reg [17:0] o1, o2;
    reg [143:0] own_q;
    always @(posedge ck) begin
        o1 <= c_ctl[17:0];
        o2 <= o1;
`ifdef KVS_GRP_R2_MUT4
        own_q <= {8{o1}};                                               // MUT 4: own status one edge early
`else
        own_q <= {8{o2}};
`endif
    end
    assign o_ctl = own_q;
    reg [34:0] xe0, xe1;
    // HHP joint event (CODEX-PICKUP-KV 11-01, COORD Q3 / 12.28b): ONE parallel copy of the EST bit xe1[0] loads the
    // lower two PC children (kvpc0 HHP head + kvpc1) from its own site while xe1[0] keeps the upper two (kvpc2/3):
    // one shared xe1 cannot reach all four child captures within 405 um.  Same D (xe0[0]), same clock, same edge
    // => y__est__0_1_b == y__est__0_1 every cycle after the first edge (no reset, like every pass flop here: the
    // regional reset hold flushes it); 0 added cycles, +1 FF per instance.  keep: opt_merge must not fold the copy.
    (* keep *) reg xe1b;
    always @(posedge ck) begin
        xe0 <= {x__tep, x__tok, x__est[0]};
        xe1 <= xe0;
`ifdef KVS_GRP_R2_MUT5
        xe1b <= x__est[0];                                              // MUT 5: EST copy one edge early
`else
        xe1b <= xe0[0];
`endif
    end
    assign {y__tep, y__tok, y__est__0_1} = xe1;
    assign y__est__0_1_b = xe1b;
endmodule

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-DATA': 40, 'YOUNG': 192, 'KEEP': 21, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 17.6 | drt_violations best 1364 last 1364 rows 14 | before-window best 225904, window best 1364 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | clever_hamilton | clever_hamilton | macros_only_0.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 2.9 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.7 h ago (136/136 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.8 h ago (136/136 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 0.9 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.9 | last meaningful line 0.1 h ago (1217/1217 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.0 | overflow best 0.3204 last 0.558 rows 60 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | pregrt_ff_hold | 1.5 | repair_TNS best 124055 last 124055 rows 912 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | postcts_gate_FF | 2.7 | last meaningful line 0.0 h ago (906/906 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-876612 | slw_sc_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.1 | last meaningful line 0.1 h ago (674/674 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 0.7 | repair_Viol best 4031 last 4031 rows 116 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 2_1_floorplan | 0.7 | repair_Viol best 4033 last 4033 rows 412 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ecstatic_shockley | ecstatic_shockley | macros_only_0.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1190247-16404 | 1190247 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 2.9 | last meaningful line 0.4 h ago (661/661 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 2.9 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2062108-18624 | 2062108 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 2.9 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2249045-2667 | 2249045 | lb_997_997 | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2475226-11273 | 2475226 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2671417-25184 | 2671417 | get5 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | s81dk_ot_s81sl_leaf__t26_abs | s81dk_ot_s81sl_leaf__t26_abs | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81dk_ot_s81sl_leaf__t53__clb66fa5cb_abs | s81dk_ot_s81sl_leaf__t53 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81dk_ot_s81sl_leaf__t62_abs | s81dk_ot_s81sl_leaf__t62_abs | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 25.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 25.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 1_synth | 1.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_3_place_gp | 2.0 | overflow best 0.3987 last 0.3987 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.9 | last meaningful line 0.3 h ago (769/769 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.8 | last meaningful line 1.3 h ago (85/85 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 65.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 6.1 | last meaningful line 0.4 h ago (835629/835629 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 1.0 | last meaningful line 0.1 h ago (15361/15361 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ot-rb-967603-0-check | ot-rb-967603-0-check | check | 0.3 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1008136-32296 | 1008136 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1041170-17958 | 1041170 | parent | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1080873-11574 | 1080873 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1089406-6744 | 1089406 | defdump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1089503-5186 | 1089503 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-220319-3930 | 220319 | macros_only_8 | 0.8 | last meaningful line -0.0 h ago (516/516 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 4.1 | last meaningful line 0.2 h ago (665/665 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 4.1 | last meaningful line 0.2 h ago (621/621 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 1.8 | last meaningful line 0.2 h ago (648/648 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | s81c911-plant | s81c911-plant | plant | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | seamrev_0ed3fefc92 | seamrev_0ed3fefc92 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 2.1 | last meaningful line 0.7 h ago (107552/107552 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 2.1 | last meaningful line 0.7 h ago (107566/107566 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | so_260198_ff_3051 | so_260198_ff_3051 | sta | 0.7 | last meaningful line 0.0 h ago (4274/4274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_260198_tt_3051 | so_260198_tt_3051 | sta | 0.7 | last meaningful line 0.0 h ago (6032/6032 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_539250_short_068d339bfd | so_539250_short_068d339bfd | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 1.0 h ago (131/131 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-874639 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 6.8 | last meaningful line 1.0 h ago (60/60 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2291 last 0.2291 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 35.8 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.3 | overflow best 0.2985 last 0.5805 rows 68 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (1399/1399 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 1.0 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 64.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-494614-0-check | ot-rb-494614-0-check | check | 0.7 | last meaningful line 0.1 h ago (6175/6175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 5.7 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 0.7 | last meaningful line 0.3 h ago (15228/15228 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 0.5 | last meaningful line 0.0 h ago (21194/21194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1068210-772 | 1068210 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1160167-22821 | 1160167 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1164872-31315 | 1164872 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | macros_only_2 | 1.5 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-520471-32325 | 520471 | run | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-587572-23446 | 587572 | abstract_exact | 0.6 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-990052-5291 | 990052 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_04e0576d3f | seamrev_04e0576d3f | check | 0.6 | last meaningful line 0.6 h ago (152/152 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_24ccdf4e0d | seamrev_24ccdf4e0d | check | 0.2 | last meaningful line 0.2 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | seamrev_f688f6ebbd | seamrev_f688f6ebbd | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 0.5 | last meaningful line 0.2 h ago (1113/1113 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 0.5 | last meaningful line 0.2 h ago (1133/1133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_EN_0__1-2320218 | kv3_bb_hg_EN_0__1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-2340328 | kv3_bb_hg_ES_3__2 | 2_1_floorplan | 0.3 | repair_Viol best 9782 last 9782 rows 315 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_4__3-2367894 | kv3_bb_hg_ES_4__3 | 2_1_floorplan | 0.2 | repair_Viol best 9802 last 9802 rows 297 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2390623 | kv3_bb_hg_WN_0__1 | 2_1_floorplan | 0.2 | repair_Viol best 10101 last 10101 rows 252 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2412807 | kv3_bb_hg_WS_3__2 | 2_1_floorplan | 0.2 | repair_Viol best 9782 last 9782 rows 263 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_4__3-2433051 | kv3_bb_hg_WS_4__3 | 2_1_floorplan | 0.2 | repair_Viol best 9802 last 9802 rows 236 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-2453149 | kv3_bb_hgi_EN_0__1 | 2_1_floorplan | 0.2 | repair_Viol best 10357 last 10357 rows 272 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-2231504 | kv3_bb_hgi_WN_0__1 | 2_1_floorplan | 0.3 | repair_Viol best 13941 last 13941 rows 272 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-2484723 | kv3_bb_pc_EN_0__1 | 2_1_floorplan | 0.2 | repair_Viol best 8513 last 8513 rows 177 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_3__2-2213172 | kv3_bb_pc_ES_3__2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2168 last 0.2168 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-2491270 | kv3_bb_pc_ES_4__3 | 2_1_floorplan | 0.2 | repair_Viol best 8648 last 8648 rows 157 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-2514839 | kv3_bb_pc_WN_0__1 | 2_1_floorplan | 0.2 | repair_Viol best 8513 last 8513 rows 137 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_3__2-2538966 | kv3_bb_pc_WS_3__2 | 2_1_floorplan | 0.2 | repair_Viol best 8648 last 8648 rows 139 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-2560374 | kv3_bb_pc_WS_4__3 | 2_1_floorplan | 0.1 | repair_Viol best 8648 last 8648 rows 98 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-2743943 | kv3_bb_pv_S_3e__pv_S_2e | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2752940 | kv3_bb_pv_S_4e__pv_S_3e | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 3.4 | last meaningful line 0.0 h ago (1084/1084 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.4 | repair_Viol best 4036 last 4036 rows 72 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.3 | repair_Violations best 727152 last 727152 rows 13 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-156816-8702 | 156816 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-210307-7374 | 210307 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 1.9 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_18c25ce7a9 | seamrev_18c25ce7a9 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_41356b8e26 | seamrev_41356b8e26 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_72c9d653d1 | seamrev_72c9d653d1 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_cad15200cb | seamrev_cad15200cb | regrid2 | 0.7 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_2119414_ff_70875 | so_2119414_ff_70875 | sta | 0.4 | last meaningful line 0.2 h ago (901/901 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2119414_tt_70875 | so_2119414_tt_70875 | sta | 0.4 | last meaningful line 0.2 h ago (908/908 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.5757 last 0.5757 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3218088 | kv3_pv_v1n | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 8.4 | last meaningful line 0.0 h ago (2624/2624 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 6.1 | repair_TNS best 116500 last 116500 rows 2993 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (6446/6446 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | postcts_gate_TT | 11.3 | last meaningful line 0.0 h ago (1756/1756 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | hat_gate_before_FF | 7.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 50.0 |  | NO-DATA: no log found |  |
| epyc8 | gallant_rosalind | gallant_rosalind | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | kvdk_kv3_hg_v1p5_abs | kvdk_kv3_hg_v1p5_abs | kv3_hg_v1p6 | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | kvdk_kv3_hg_v1p6_abs | kvdk_kv3_hg_v1p6_abs | kv3_hg_v1p6 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | laughing_kare | laughing_kare | merged_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | ot-rb-2309478-2-check_digest | ot-rb-2309478-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-0-check | ot-rb-2772532-0-check | check | 0.8 | last meaningful line 0.1 h ago (15364/15364 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-2949148-0-check | ot-rb-2949148-0-check | check | 0.7 | last meaningful line 0.1 h ago (6173/6173 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2178136-16208 | 2178136 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3191300-9528 | 3191300 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | s81dk_ot_s81sl_leaf__t32_abs | s81dk_ot_s81sl_leaf__t32_abs | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_2603344_short_75813ea956 | so_2603344_short_75813ea956 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2620498_short_d756502a5b | so_2620498_short_d756502a5b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3286524_ff_91441 | so_3286524_ff_91441 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_3286524_tt_91441 | so_3286524_tt_91441 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | zealous_euclid | zealous_euclid | merged_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.7877 last 0.7969 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.7 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (759/775 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (6640/6641 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7209/7209 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (335/339 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.7453 last 0.7522 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 2.8 | last meaningful line 0.2 h ago (427/427 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 2.8 | last meaningful line 0.4 h ago (427/427 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v3_abs | kvdk_kv3_hg_v3_abs | kv3_hg_v1__r889141819 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-1906645-1-check_digest | ot-rb-1906645-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-644652-0-check | ot-rb-644652-0-check | check | 1.2 | last meaningful line 0.1 h ago (15372/15372 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | macros_only_3 | 0.8 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1923445-21086 | 1923445 | kv3_hg_v1__r889141819 | 0.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2079910-22780 | 2079910 | check | 0.2 | last meaningful line 0.0 h ago (15372/15372 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | qp-vak2 | qp-vak2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | qp-vak3 | qp-vak3 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | s81dk_ot_s81sl_leaf__t69_abs | s81dk_ot_s81sl_leaf__t69_abs | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_ee90c78c0f | seamrev_ee90c78c0f | check | 0.4 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_1736923_short_e03de4d5ad | so_1736923_short_e03de4d5ad | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1998412_ff_18516 | so_1998412_ff_18516 | sta | 0.2 | last meaningful line 0.1 h ago (973/973 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1998412_tt_18516 | so_1998412_tt_18516 | sta | 0.2 | last meaningful line 0.1 h ago (1039/1039 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_runs_kit4n_v2e_tiles_sample_plan | tiles_runs_kit4n_v2e_tiles_sample_plan | plan | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 1.0 h ago (146/146 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 3.4 | last meaningful line 0.1 h ago (344/345 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 3.5 | overflow best 0.2999 last 0.2999 rows 42 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | ot-rb-1181784-3-check_gaps | ot-rb-1181784-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 1.8 | last meaningful line 0.1 h ago (402805/402805 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | ot-rb-2716856-0-check | ot-rb-2716856-0-check | check | 0.3 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 0.1 | last meaningful line 0.0 h ago (2400/2400 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | merged_2 | 2.6 | last meaningful line -0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2511395-17276 | 2511395 | check | 0.3 | last meaningful line 0.3 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3580256-6397 | 3580256 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 2.7 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 3.0 | last meaningful line 0.2 h ago (459/459 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_1152936_ff_81937 | so_1152936_ff_81937 | sta | 0.8 | last meaningful line 0.1 h ago (796/796 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_1152936_tt_81937 | so_1152936_tt_81937 | sta | 0.8 | last meaningful line 0.1 h ago (799/799 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_2008556_pg_78796 | so_2008556_pg_78796 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3425571_ff_58797 | so_3425571_ff_58797 | sta | 0.1 | last meaningful line -0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3425571_tt_58797 | so_3425571_tt_58797 | sta | 0.1 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3425975_ff_30609 | so_3425975_ff_30609 | sta | 0.1 | last meaningful line 0.0 h ago (696/696 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3425975_tt_30609 | so_3425975_tt_30609 | sta | 0.1 | last meaningful line 0.0 h ago (698/698 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 1.4 |  | NO-DATA: no log found |  |
| intel3 | distracted_cori | distracted_cori | merged_3.m3 | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 10.6 | last meaningful line 1.0 h ago (403/404 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (410/412 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (414/416 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | selrange | 2.6 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 1.3 h ago (130/130 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_3_place_gp | 0.8 | overflow best 0.5165 last 0.5165 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_3_place_gp | 0.8 | overflow best 0.5376 last 0.5376 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (300/300 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 65.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 2.6 | last meaningful line 0.4 h ago (432578/432578 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 2.1 | last meaningful line 0.2 h ago (21204/21204 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 1.8 | last meaningful line 0.4 h ago (21197/21197 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 0.7 | last meaningful line 0.2 h ago (9030/9030 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-1382204-20619 | 1382204 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1522661-2457 | 1522661 | grt | 0.1 | last meaningful line 0.0 h ago (48/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_0 | 2.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_0 | 1.9 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-257921-20380 | 257921 | run | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-287074-20889 | 287074 | run | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-3138335-22681 | 3138335 | lb_997_997 | 1.5 | last meaningful line 1.3 h ago (118/118 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 1.5 |  | NO-DATA: no log found |  |
| intel3 | otc-387383-5427 | 387383 | check | 0.8 | last meaningful line 0.5 h ago (184/184 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-396922-13374 | 396922 | run | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 3.1 | last meaningful line 3.0 h ago (6/6 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 0.9 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | probe_arr_tt | probe_arr_tt | probe | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_20a9aaf968 | seamrev_20a9aaf968 | check | 0.3 | last meaningful line 0.2 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_43473330df | seamrev_43473330df | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_95194ddabc | seamrev_95194ddabc | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_f07356532e | seamrev_f07356532e | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1745008_ff_58898 | so_1745008_ff_58898 | sta | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1745008_tt_58898 | so_1745008_tt_58898 | sta | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3541020_short_96906eca8b | so_3541020_short_96906eca8b | scan | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_587232_ff_83732 | so_587232_ff_83732 | sta | 0.6 | last meaningful line -0.0 h ago (21991/21991 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_587232_tt_83732 | so_587232_tt_83732 | sta | 0.6 | last meaningful line -0.0 h ago (47694/47694 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_614883_short_9fb7eae971 | so_614883_short_9fb7eae971 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_772981_pg_2391 | so_772981_pg_2391 | pg_check | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | zealous_yalow | zealous_yalow | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | s81dk_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97_bm | s81dk_col_h9_r0_p2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e_bm | s81dk_col_h9_r0_p2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r0_p6__t1__pv7808008f_abs | s81dk_col_h9_r0_p6__t1 | serdes__t3 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r0_p6__t1__pv8241ebb8_abs | s81dk_col_h9_r0_p6__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r0_p6__t1__pv87853a7e_abs | s81dk_col_h9_r0_p6__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-676672-10520 | 676672 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-74210-10906 | 74210 | route | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-776080-19361 | 776080 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531_abs | s81dk_col_h10_r0_p1__t1 | ot_s81sl_leaf__t3 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b_abs | s81dk_col_h9_r0_p3__t1 | r2_fetch | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b_bm | s81dk_col_h9_r0_p3__t1 | ot_s81sl_leaf__t3 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c_abs | s81dk_col_h9_r0_p4__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p5__t1__pvf731e6ec_abs | s81dk_col_h9_r0_p5__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-1001101 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664-ins | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p2__t1__cl0045af7b__pve183b536_abs | s81dk_col_h9_r0_p2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p6__t1__pv082a7609_abs | s81dk_col_h9_r0_p6__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-9964-18371 | 9964 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 7.9 | last meaningful line 0.9 h ago (1846/1950 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | pregrt_ff_hold | 3.9 | repair_TNS best 0 last 0 rows 122 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 7.7 | last meaningful line 0.2 h ago (683/683 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 7.7 | last meaningful line 0.2 h ago (472/472 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 8.3 | last meaningful line 0.4 h ago (463/463 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 10.3 | last meaningful line 0.4 h ago (484/484 lines) | PROGRESS: log still growing |  |

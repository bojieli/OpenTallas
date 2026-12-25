# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 16:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 136, 'NO-DATA': 41, 'KEEP': 9, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 21.8 | drt_violations best 1112 last 1627 rows 19 | before-window best 1831, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:6303 -> 10:1077 | GRT-LABEL: DESIGN-FAIL: overflow 1077 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.9 | repair_Violations best 3662 last 3662 rows 16 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | selrange | 0.9 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.8 | overflow best 0.2655 last 0.2656 rows 321 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-1524471 | kv3_bb_hg_EN_0__1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (323/324 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 2.2 | last meaningful line 0.1 h ago (316/317 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 1.7 | last meaningful line 0.5 h ago (414/415 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 5.2 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 7.1 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (1397/1737 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-735044 | ot_s81sl_leaf__t2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 6.9 | drt_violations best 341 last 341 rows 4 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (373/374 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.8 | last meaningful line 1.5 h ago (815/815 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.0 h ago (893/893 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 4.9 | last meaningful line 0.0 h ago (1008/1008 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | kvdk_kv3_hgi_abs | kvdk_kv3_hgi_abs | kv3_pc_v1__cl7f648944__r8898d69cf | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvdk_kv3_pc_v1__cl7f648944__r8898d69cf_abs | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8898d69cf | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvt_hubCpath_ff | kvt_hubCpath_ff | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | kvt_hubCpath_tt | kvt_hubCpath_tt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 1.3 | last meaningful line 0.2 h ago (15366/15366 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1398267-22996 | 1398267 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1455741-4181 | 1455741 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1466357-8759 | 1466357 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1543144-31524 | 1543144 | job | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-421491-9394 | 421491 | route | 0.7 | last meaningful line 0.0 h ago (402/402 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-439887-10076 | 439887 | route | 0.7 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_1076163_short_8a54ca49a9 | so_1076163_short_8a54ca49a9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-227900 | dsdv_slice_c1x_C__t9 | 4_1_cts | 0.4 | repair_Violations best 28557 last 28557 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-400733 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-62923 | kv3_bb_hg_WS_3__2 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 1.7 | last meaningful line 0.3 h ago (323/324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 3_1_place_gp_skip_io | 3.1 | overflow best 0.5762 last 0.5762 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-515075 | kv3_pv_v1n | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-585389 | kv3_pv_v3 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-219245 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.4 | repair_Violations best 8118 last 8118 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.9 | last meaningful line 3.2 h ago (1540/2551 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 5.3 | last meaningful line 0.2 h ago (431/431 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 68.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 5.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 10.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-229522-10588 | 229522 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3968995-16146 | 3968995 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 5.7 | last meaningful line 5.6 h ago (1/1 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 4.3 | last meaningful line -0.0 h ago (134382/134382 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 4.3 | last meaningful line -0.0 h ago (66147/66147 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 4.8 | last meaningful line 0.2 h ago (154021/154021 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 4.8 | last meaningful line -0.0 h ago (132615/132615 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (325/326 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_2_route | 2.3 | drt_violations best 11891 last 11891 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 3.5 | drt_violations best 14277 last 14277 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 6_report | 3.6 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 3.6 | drt_violations best 12108 last 12108 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 3.6 | drt_violations best 1124 last 1124 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 3.5 | drt_violations best 1152 last 1152 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_5_place_dp | 7.7 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-2664090 | kv3_pv_v5e | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-3214106 | kv3_pv_v7 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 3_3_place_gp | 1.8 | overflow best 0.3067 last 0.3218 rows 57 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | postplace_setup | 4.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.6 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.6 | repair_Violations best 118192 last 118192 rows 105 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | ot-rb-3230784-0-check | ot-rb-3230784-0-check | check | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3857453-8683 | 3857453 | run | 1.8 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 7.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_5a5b8e4e1a | seamrev_5a5b8e4e1a | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2265675_short_76765eae96 | so_2265675_short_76765eae96 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3209834_ff_72963 | so_3209834_ff_72963 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3209834_tt_72963 | so_3209834_tt_72963 | sta | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3220900_ff_39000 | so_3220900_ff_39000 | sta | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3220900_tt_39000 | so_3220900_tt_39000 | sta | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tfreach-kvdock | tfreach-kvdock | verify3 | 0.9 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_runs_sample5_rt_tiles_t15_5_a2 | tiles_runs_sample5_rt_tiles_t15_5_a2 | drt | 0.0 | last meaningful line 0.0 h ago (808/808 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | brave_agnesi | brave_agnesi | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-2076178 | cbf_q00_s2 | 3_3_place_gp | 0.7 | overflow best 0.171 last 0.171 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 0.7 h ago (130/130 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 2.4 | drt_violations best 17045 last 17045 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | hat_gate_after_FF | 10.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (351/355 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-3317532 | svc_hi_dsdv_svc_rs__t5 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 54.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-518295-28167 | 518295 | route | 1.5 | last meaningful line 0.1 h ago (547/547 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | deck_pin | 1.7 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch2_tt | qsphi_arch2_tt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch_ff_ff | qsphi_arch_ff_ff | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_4178394_ff_54645 | so_4178394_ff_54645 | sta | 1.7 | last meaningful line 0.2 h ago (110816/110816 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_4178394_tt_54645 | so_4178394_tt_54645 | sta | 1.7 | last meaningful line 0.2 h ago (110869/110869 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_651102_ff_20567 | so_651102_ff_20567 | sta | 1.4 | last meaningful line 0.1 h ago (110816/110816 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_651102_tt_20567 | so_651102_tt_20567 | sta | 1.4 | last meaningful line 0.1 h ago (110869/110869 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_runs_sample4_rt_tiles_t15_12_a2 | tiles_runs_sample4_rt_tiles_t15_12_a2 | drt | 0.1 | last meaningful line 0.0 h ago (829/829 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t16_10 | tiles_runs_sample5_rt_tiles_t16_10 | drt | 0.1 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t21_25 | tiles_runs_sample5_rt_tiles_t21_25 | drt | 0.4 | last meaningful line 0.0 h ago (1362/1362 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (530/530 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2257851 | hd_lep0N | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3273464 | hd_lep0N | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | pregrt_ff_hold | 7.2 | repair_TNS best 949475 last 949475 rows 668 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | postcts_gate_FF | 4.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | tt_setup_repair | 3.9 | repair_TNS best 6565.48 last 6565.48 rows 543 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | kvdk_kv3_pc_v1__cl23f6a148_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl4ea58a5c__r84d0332e1 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvdk_kv3_pc_v1__cl4ea58a5c__r84d0332e1_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl4ea58a5c__r84d0332e1 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2776765-25555 | 2776765 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 3.7 | last meaningful line 0.2 h ago (724/724 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3933461-27947 | 3933461 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 2.5 | last meaningful line 2.5 h ago (10/10 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | seamrev_81f0610e11 | seamrev_81f0610e11 | check | 0.0 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3843127_ff_60860 | so_3843127_ff_60860 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3843127_tt_60860 | so_3843127_tt_60860 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_FF | 1.9 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.8 | last meaningful line 3.8 h ago (53/53 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.4 | last meaningful line 3.0 h ago (76/76 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | ot-rb-1029627-0-check | ot-rb-1029627-0-check | check | 0.7 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-1666523-0-check | ot-rb-1666523-0-check | check | 0.5 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-1735842-0-check | ot-rb-1735842-0-check | check | 0.5 | last meaningful line 0.1 h ago (11168/11168 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-1745010-0-check | ot-rb-1745010-0-check | check | 0.5 | last meaningful line 0.1 h ago (207669/207669 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-2322781-1-check_digest | ot-rb-2322781-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2431787-0-check | ot-rb-2431787-0-check | check | 0.3 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 6.0 | last meaningful line 1.1 h ago (402811/402811 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 1.4 | last meaningful line 0.2 h ago (2773/2773 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | ot-rb-68209-1-check_digest | ot-rb-68209-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 6.4 |  | NO-DATA: no log found |  |
| intel2 | otc-1702917-14448 | 1702917 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-2135192-1997 | 2135192 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2941927-8037 | 2941927 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3086070-6141 | 3086070 | deck_pin | 1.4 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | macros_only.clip | 0.9 |  | NO-DATA: empty log |  |
| intel2 | otc-756221-27219 | 756221 | - | 3.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | seamrev_02c8eaa1ad | seamrev_02c8eaa1ad | check | 0.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | seamrev_148098cc04 | seamrev_148098cc04 | check | 0.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | seamrev_a3ecf4ef54 | seamrev_a3ecf4ef54 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | seamrev_a8a1585683 | seamrev_a8a1585683 | check | 0.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2769640_short_45250970cb | so_2769640_short_45250970cb | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3467816_ff_58730 | so_3467816_ff_58730 | sta | 1.3 | last meaningful line 0.0 h ago (85364/85364 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_3467816_tt_58730 | so_3467816_tt_58730 | sta | 1.3 | last meaningful line 0.0 h ago (85386/85386 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_536212_ff_41060 | so_536212_ff_41060 | sta | 0.9 | last meaningful line -0.0 h ago (64626/64626 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_536212_tt_41060 | so_536212_tt_41060 | sta | 0.9 | last meaningful line 0.0 h ago (65054/65054 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 2.8 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-78774 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6313/6313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.2 | overflow best 0.5274 last 0.7636 rows 56 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3n-3756816 | kv3_pv_v3n | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9640/9640 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t30-3799251 | ot_s81sl_leaf__t30 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (356/1373 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-702927 | svc_lo_dsdv_svc_rs__t4 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 69.4 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hroot | kvt_path_kv3_hroot | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-351104-0-check | ot-rb-351104-0-check | check | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | ot-rb-3963254-1-check_digest | ot-rb-3963254-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-4079717-1-check_digest | ot-rb-4079717-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-4091311-0-check | ot-rb-4091311-0-check | check | 0.5 | last meaningful line 0.3 h ago (15232/15232 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_1 | 6.3 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | deck_pin | 6.2 | last meaningful line 6.0 h ago (1/1 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 5.7 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| intel3 | otc-3850049-16560 | 3850049 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | otc-52624-17698 | 52624 | run | 0.4 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-581200-1946 | 581200 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-593238-20937 | 593238 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-855693-21516 | 855693 | dump_after | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 3.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 5.2 | last meaningful line 0.0 h ago (1097/1097 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | seamrev_360a44bc8a | seamrev_360a44bc8a | check | 0.1 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_4052dd2d8c | seamrev_4052dd2d8c | regrid3 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_8ee3ea8d7d | seamrev_8ee3ea8d7d | check | 0.8 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | seamrev_903368b7a1 | seamrev_903368b7a1 | regrid3 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_fc17d56e82 | seamrev_fc17d56e82 | regrid3 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1905844_short_0c6f6a704f | so_1905844_short_0c6f6a704f | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 1.4 | last meaningful line 0.3 h ago (2609/2609 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 1.4 | last meaningful line 0.3 h ago (2617/2617 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_3873869_ff_52990 | so_3873869_ff_52990 | sta | 0.6 | last meaningful line 0.0 h ago (2141/2141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_3873869_tt_52990 | so_3873869_tt_52990 | sta | 0.6 | last meaningful line 0.0 h ago (2166/2166 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | tiles_runs_sample4_rt_tiles_t14_12_a1 | tiles_runs_sample4_rt_tiles_t14_12_a1 | drt | 0.1 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6 | tiles_runs_sample5_rt_tiles_t14_6 | drt | 0.9 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-359112-24833 | 359112 | run | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r2__t1__clce45cab5__pv14626557_bm | s81dk_col_h9_r2__t1 | col_h9_r2__t1__clce45cab5__pv14626557 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_dsdv_slice_lepw_mus_C__t1_bm | s81dk_dsdv_slice_lepw_mus_C__t1_bm | col_h9_r2__t1__clce45cab5__pv14626557 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff_abs | s81dk_col_h9_r0_p2__t1 | col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r1__t1__cl49d7a23e__pv047ea3b3_bm | s81dk_col_h9_r1__t1 | col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2887191-27241 | 2887191 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593 | s2eco-dp_col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 5_1_grt | 3.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | pregrt_ff_hold | 1.9 | repair_TNS best 0 last 0 rows 24 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 7.1 | last meaningful line 0.9 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 7.1 | last meaningful line 0.2 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 11.9 | last meaningful line 0.4 h ago (739/739 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 7.6 | drt_violations best 8875 last 8875 rows 3 | before-window best 70011, window best 8875 | PROGRESS: drt_violations improved 87.3 % in window |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 7.3 | last meaningful line 0.4 h ago (524/524 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 6.4 | last meaningful line 4.3 h ago (410/1421 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-glue-4093749 | glue | tt_setup_repair | 7.6 | repair_TNS best 0 last 0 rows 97 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel3 | dpkit-kv3_pv_v12-3756971 | kv3_pv_v12 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

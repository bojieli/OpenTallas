# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 156, 'NO-DATA': 39, 'KEEP': 6, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 21.1 | drt_violations best 1112 last 4594 rows 18 | before-window best 2456, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | selrange | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.1 | overflow best 0.2709 last 0.4334 rows 215 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 2.9 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-2258623 | kv3_bb_hg_EN_0__1 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (316/317 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-3850457 | kv3_bb_hg_EN_0__1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9753 last 0.9753 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (315/316 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 1.4 | last meaningful line 0.1 h ago (306/307 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 1.0 | last meaningful line 0.2 h ago (410/411 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 4.4 | last meaningful line 1.8 h ago (336/336 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_2_place_iop | 6.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | pregrt_ff_hold | 2.1 | repair_TNS best 516.313 last 516.313 rows 1728 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 6.2 | drt_violations best 14900 last 14900 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (363/364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.1 | last meaningful line 0.8 h ago (815/815 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.1 | repair_Viol best 3070 last 3070 rows 548 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.2 | overflow best 0.6 last 0.6 rows 23 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 0.5 | last meaningful line 0.1 h ago (15358/15358 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3868975-18715 | 3868975 | check | 0.4 | last meaningful line 0.4 h ago (182/182 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 29.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 29.1 |  | NO-DATA: no log found |  |
| epyc10 | tiles_runs_sample3_rt_tiles_t5_19_a2 | tiles_runs_sample3_rt_tiles_t5_19_a2 | drt | 0.1 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 3.3 | overflow best 0.6157 last 0.7385 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_hg_ES_3__2-1937428 | kv3_bb_hg_ES_3__2 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_2_route | 1.5 | drt_violations best 3009 last 3009 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 6.4 | last meaningful line 1.0 h ago (809/809 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 0.4 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 68.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-2-check_digest | ot-rb-2182879-2-check_digest | check_digest | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 0.6 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1678586-12075 | 1678586 | parent | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1977166-1333 | 1977166 | route | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1999579-25750 | 1999579 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 2.7 | last meaningful line 0.2 h ago (631/631 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 5.3 | last meaningful line 0.2 h ago (732/732 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 3.6 | last meaningful line 0.2 h ago (432591/432591 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | s81c911-wrP | s81c911-wrP | checkP | 2.4 | last meaningful line 0.2 h ago (432587/432587 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_1505756_ff_83067 | so_1505756_ff_83067 | sta | 0.5 | last meaningful line 0.0 h ago (789/789 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1505756_tt_83067 | so_1505756_tt_83067 | sta | 0.5 | last meaningful line 0.1 h ago (800/800 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1780827_ff_45078 | so_1780827_ff_45078 | sta | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1780827_tt_45078 | so_1780827_tt_45078 | sta | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | selrange | 1.5 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.9 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 3.1 | repair_Violations best 2956 last 2956 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-4021780 | kv3_bb_hg_WS_3__2 | 2_1_floorplan | 0.1 | repair_Viol best 9782 last 9782 rows 65 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-4058819 | kv3_bb_hg_WS_3__2 | 2_1_floorplan | 0.0 | repair_Viol best 9782 last 9782 rows 65 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.1 h ago (547/547 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (1540/2549 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 4.5 | last meaningful line 0.6 h ago (427/427 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 68.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3968962-0-check_gaps | ot-rb-3968962-0-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 9.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3799705-23065 | 3799705 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3821660-23790 | 3821660 | lb_997_997 | 0.3 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3968995-16146 | 3968995 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged_7 | 5.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 1.6 | last meaningful line 0.2 h ago (217043/217043 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 3.6 | last meaningful line 1.0 h ago (3935/3935 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 3.6 | last meaningful line 1.0 h ago (5062/5062 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | so_1790319_pg_82424 | so_1790319_pg_82424 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 4.0 | last meaningful line -0.0 h ago (47772/47772 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 4.0 | last meaningful line 1.5 h ago (5061/5061 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 11.4 | last meaningful line 0.8 h ago (778/779 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-1506670 | kv3_bb_hg_ES_3__2 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (317/318 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 2.8 | drt_violations best 14277 last 14277 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (310/311 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 2.9 | drt_violations best 11676 last 11676 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 2.9 | drt_violations best 12108 last 12108 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 2.9 | drt_violations best 13015 last 13015 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 2.8 | drt_violations best 13848 last 13848 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_4_place_resized | 6.9 | repair_Remaining best 188932 last 188932 rows 508 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7135 last 0.7135 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.8 | repair_Violations best 142159 last 142159 rows 85 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-3857453-8683 | 3857453 | run | 1.0 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 6.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_06a76d64ca | seamrev_06a76d64ca | check | 0.7 | last meaningful line 0.5 h ago (128/128 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | seamrev_42c62c6481 | seamrev_42c62c6481 | check | 0.1 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tfreach-kvdock | tfreach-kvdock | verify4 | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample3_rt_tiles_t26_14_a1 | tiles_runs_sample3_rt_tiles_t26_14_a1 | drt | 0.2 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_runs_sample5_rt_tiles_t15_5 | tiles_runs_sample5_rt_tiles_t15_5 | drt | 0.1 | last meaningful line 0.0 h ago (816/816 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_worker_test_tiles_t14_9_a1 | tiles_runs_worker_test_tiles_t14_9_a1 | drt | 0.1 | last meaningful line 0.0 h ago (789/789 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1170022 | dsdv_slice_c1x_C__t9 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | 5_1_grt | 1.6 | last meaningful line 0.8 h ago (368/1387 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | tt_setup_repair | 1.1 | repair_Violations best 15063 last 15093 rows 115 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 1.7 | last meaningful line 0.1 h ago (302/303 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 9.6 | last meaningful line 0.1 h ago (1618/1629 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | pregrt_ff_hold | 3.0 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1205781 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.3 | repair_Violations best 3234 last 3234 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 53.5 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1650862-0-check_gaps | ot-rb-1650862-0-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1727215-19928 | 1727215 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-518295-28167 | 518295 | route | 0.8 | last meaningful line 0.1 h ago (541/541 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | macros_only.clip | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch_tt | qsphi_arch_tt | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_q01_arch_tt | qsphi_q01_arch_tt | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_d28a541808 | seamrev_d28a541808 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4178394_ff_54645 | so_4178394_ff_54645 | sta | 1.0 | last meaningful line 0.2 h ago (2108/2108 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_4178394_tt_54645 | so_4178394_tt_54645 | sta | 1.0 | last meaningful line 0.2 h ago (2161/2161 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_651102_ff_20567 | so_651102_ff_20567 | sta | 0.7 | last meaningful line 0.1 h ago (2102/2102 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_651102_tt_20567 | so_651102_tt_20567 | sta | 0.7 | last meaningful line 0.0 h ago (2155/2155 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t15_6 | tiles_runs_sample5_rt_tiles_t15_6 | drt | 0.1 | last meaningful line -0.0 h ago (748/748 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-2193888 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2257851 | hd_lep0N | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | tt_setup_repair | 6.5 | repair_TNS best 17966.9 last 17966.9 rows 61 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (9114/9114 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | ot-rb-2062426-0-check | ot-rb-2062426-0-check | check | 0.6 | last meaningful line 0.1 h ago (2530/2530 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2544143-27243 | 2544143 | geom_eol | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2776765-25555 | 2776765 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 2.9 | last meaningful line 0.2 h ago (670/670 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 1.8 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | seamrev_0e070b860d | seamrev_0e070b860d | check | 0.2 | last meaningful line 0.2 h ago (183/183 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1941314_short_c5742f7254 | so_1941314_short_c5742f7254 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_kit4n_v2e_seam_pair3_tiles_merge | tiles_kit4n_v2e_seam_pair3_tiles_merge | merge | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.6 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_TT | 1.2 | last meaningful line 0.1 h ago (3094/3094 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 6.9 | drt_violations best 12881 last 12881 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.0 | last meaningful line 3.0 h ago (53/53 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.7 | last meaningful line 2.3 h ago (76/76 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 5.3 | last meaningful line 0.4 h ago (402811/402811 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 3.6 | last meaningful line 0.1 h ago (2544/2544 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 0.7 | last meaningful line 0.1 h ago (2771/2771 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-546936-0-check | ot-rb-546936-0-check | check | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-68209-0-check | ot-rb-68209-0-check | check | 0.3 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-68853-0-check | ot-rb-68853-0-check | check | 0.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-70956-0-check | ot-rb-70956-0-check | check | 0.3 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 5.6 |  | NO-DATA: no log found |  |
| intel2 | otc-3086070-6141 | 3086070 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel2 | otc-4090352-10353 | 4090352 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | parent | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-635721-15948 | 635721 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-684399-1250 | 684399 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | - | 3.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_305642_short_91bf0827f2 | so_305642_short_91bf0827f2 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3467816_ff_58730 | so_3467816_ff_58730 | sta | 0.6 | last meaningful line 0.3 h ago (1299/1299 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_3467816_tt_58730 | so_3467816_tt_58730 | sta | 0.6 | last meaningful line 0.3 h ago (1322/1322 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_536212_ff_41060 | so_536212_ff_41060 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_536212_tt_41060 | so_536212_tt_41060 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_541952_short_b37e8472ae | so_541952_short_b37e8472ae | scan | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_880370_pg_65925 | so_880370_pg_65925 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_920891_ff_21439 | so_920891_ff_21439 | sta | 0.0 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_920891_tt_21439 | so_920891_tt_21439 | sta | 0.0 | last meaningful line -0.0 h ago (306/306 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.6 | last meaningful line 3.5 h ago (410/1419 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.9 | last meaningful line 3.7 h ago (414/1425 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 2.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 6.1 | overflow best 0.2205 last 0.2205 rows 79 | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 6.8 | last meaningful line 0.1 h ago (6911/6911 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | tt_setup_repair_grt | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 68.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2085304-2-check_digest | ot-rb-2085304-2-check_digest | check_digest | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | ot-rb-2463024-1-check_digest | ot-rb-2463024-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-2769986-1-check_digest | ot-rb-2769986-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-3261973-0-check | ot-rb-3261973-0-check | check | 0.2 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-536016-3-check_gaps | ot-rb-536016-3-check_gaps | check_gaps | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-1607142-10153 | 1607142 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_1 | 5.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | merged_1 | 5.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | parent_only_3 | 3.1 | last meaningful line -0.0 h ago (332/332 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3136303-8990 | 3136303 | otrun | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 5.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | parent | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3576610-16753 | 3576610 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-3654244-18240 | 3654244 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3672050-14434 | 3672050 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3672239-3197 | 3672239 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 2.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 4.4 | last meaningful line 0.1 h ago (462/462 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | seamrev_8ee3ea8d7d | seamrev_8ee3ea8d7d | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | seamrev_dffd5342fd | seamrev_dffd5342fd | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1633371_short_1aaa5b470a | so_1633371_short_1aaa5b470a | scan | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1905844_ff_27061 | so_1905844_ff_27061 | sta | 1.0 | last meaningful line 0.2 h ago (795/795 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_1905844_tt_27061 | so_1905844_tt_27061 | sta | 1.0 | last meaningful line 0.2 h ago (806/806 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 0.7 | last meaningful line 0.2 h ago (1515/1515 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 0.7 | last meaningful line 0.2 h ago (1518/1518 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_3338674_short_587a872c5d | so_3338674_short_587a872c5d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3488086_short_c0c3f6b522 | so_3488086_short_c0c3f6b522 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_503396_pg_66031 | so_503396_pg_66031 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | tiles_runs_sample4_rt_tiles_t14_12 | tiles_runs_sample4_rt_tiles_t14_12 | drt | 0.4 | last meaningful line 0.0 h ago (1063/1063 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6 | tiles_runs_sample5_rt_tiles_t14_6 | drt | 0.1 | last meaningful line 0.0 h ago (818/818 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pv8b5a5980_bm | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pvf390b1f5_abs | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba_abs | s81dk_col_h9_r0_p3__t1 | col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 9.6 | last meaningful line 1.1 h ago (835635/835635 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 7.6 | last meaningful line 0.4 h ago (724/724 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_pv_v3-3594824 | kv3_pv_v3 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | pregrt_ff_hold | 2.5 | repair_TNS best 0 last 0 rows 103 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 6.3 | last meaningful line 0.2 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 6.3 | last meaningful line 0.4 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 11.2 | last meaningful line 0.6 h ago (737/737 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 6.5 | last meaningful line 0.2 h ago (520/520 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 6.6 | grt_overflow best 0 last 803 rows 2 | PROGRESS: grt_overflow reached 0 |  |

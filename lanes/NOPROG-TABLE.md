# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 15:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 152, 'NO-DATA': 46, 'KEEP': 8, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 20.8 | drt_violations best 1112 last 4594 rows 18 | before-window best 3083, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 6.1 | overflow best 0.1988 last 0.1998 rows 643 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 4.9 | overflow best 0.1944 last 0.198 rows 249 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.8 | overflow best 0.2709 last 0.2728 rows 181 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.4957 last 0.4957 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-2258623 | kv3_bb_hg_EN_0__1 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (314/315 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-3850457 | kv3_bb_hg_EN_0__1 | 2_1_floorplan | 0.1 | repair_Viol best 10101 last 10101 rows 160 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 1.2 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 0.7 | last meaningful line 0.3 h ago (408/409 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 4.2 | last meaningful line 1.5 h ago (336/336 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 6.1 | overflow best 0.3825 last 0.3825 rows 88 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | pregrt_ff_hold | 1.9 | repair_TNS best 240792 last 240792 rows 602 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 5.9 | drt_violations best 84154 last 84154 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (360/360 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.8 | last meaningful line 0.5 h ago (815/815 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.8 | repair_Viol best 3070 last 3070 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.9 | overflow best 0.6756 last 0.6756 rows 9 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | kvdk_kv3_pc_v1__cl7f648944__r8c6505067_abs | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8c6505067 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvdk_kv3_pc_v1__cl7f648944__r8d9b5d53e_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8c6505067 | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 0.3 | last meaningful line 0.1 h ago (15230/15230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3868975-18715 | 3868975 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3975739-1648 | 3975739 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3979316-32689 | 3979316 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3980419-26978 | 3980419 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3981681-18555 | 3981681 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4048015-21931 | 4048015 | ctl2 | 0.0 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 28.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 28.9 |  | NO-DATA: no log found |  |
| epyc10 | tiles_runs_sample3_rt_tiles_t5_19_a1 | tiles_runs_sample3_rt_tiles_t5_19_a1 | drt | 0.1 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 3.0 | overflow best 0.6332 last 0.7909 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_pc_WS_3__2-2655307 | kv3_bb_pc_WS_3__2 | kit_views | 2.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_2_route | 1.3 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 6.1 | last meaningful line 0.7 h ago (809/809 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 68.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-2-check_digest | ot-rb-2182879-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 0.3 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1678586-12075 | 1678586 | parent | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1712295-15204 | 1712295 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 2.4 | last meaningful line 0.2 h ago (629/629 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 5.0 | last meaningful line 0.2 h ago (730/730 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 3.4 | last meaningful line 0.2 h ago (432589/432589 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | s81c911-wrP | s81c911-wrP | checkP | 2.1 | last meaningful line 0.1 h ago (432585/432585 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | so_1505756_ff_83067 | so_1505756_ff_83067 | sta | 0.2 | last meaningful line 0.1 h ago (386/386 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1505756_tt_83067 | so_1505756_tt_83067 | sta | 0.2 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1668055_pg_97026 | so_1668055_pg_97026 | kit_views | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | selrange | 1.3 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.7793 last 0.7793 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 2.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.1 h ago (543/543 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.6 | repair_Violations best 1.79187e+06 last 1.79187e+06 rows 29 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.9 | last meaningful line 2.2 h ago (1540/2549 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 4.3 | last meaningful line 0.4 h ago (427/427 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 67.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3817081-0-check_gaps | ot-rb-3817081-0-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 9.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3251793-8457 | 3251793 | route | 0.8 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3591820-12663 | 3591820 | drc_truth | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3742129-17397 | 3742129 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-3799705-23065 | 3799705 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3810329-27718 | 3810329 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3821660-23790 | 3821660 | lb_997_997 | 0.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 4.7 | last meaningful line 4.6 h ago (1/1 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 1.4 | last meaningful line 0.1 h ago (217041/217041 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 3.3 | last meaningful line 0.8 h ago (3935/3935 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 3.3 | last meaningful line 0.8 h ago (5062/5062 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | so_1790319_pg_82424 | so_1790319_pg_82424 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 3.8 | last meaningful line 1.3 h ago (3939/3939 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 3.8 | last meaningful line 1.3 h ago (5061/5061 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 11.1 | last meaningful line 0.5 h ago (778/779 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-1506670 | kv3_bb_hg_ES_3__2 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 1.6 | last meaningful line 0.2 h ago (315/316 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (308/309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 2.6 | drt_violations best 11676 last 11676 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 2.6 | drt_violations best 12108 last 12108 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 2.6 | drt_violations best 13015 last 13015 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 2.5 | drt_violations best 13848 last 13848 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 6.7 | overflow best 0.0991 last 0.0991 rows 285 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_4_place_resized | 3.6 | last meaningful line 0.1 h ago (605/605 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.6 | repair_Violations best 150040 last 150040 rows 79 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | ot-rb-1693179-0-check | ot-rb-1693179-0-check | check | 1.8 | last meaningful line 0.2 h ago (21421/21421 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 2.7 | last meaningful line 0.2 h ago (2553/2553 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3857453-8683 | 3857453 | run | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_06a76d64ca | seamrev_06a76d64ca | check | 0.5 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | tt_setup_repair | 2.2 | repair_Viol best 28 last 28 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1170022 | dsdv_slice_c1x_C__t9 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (368/1383 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | tt_setup_repair | 0.9 | repair_Violations best 15063 last 15091 rows 81 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 1.4 | last meaningful line 0.1 h ago (296/297 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (1584/1584 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | tt_setup_measure | 2.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1205781 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 53.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3060915-0-check | ot-rb-3060915-0-check | check | 1.4 | last meaningful line 0.1 h ago (21139/21139 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-518295-28167 | 518295 | route | 0.5 | last meaningful line 0.1 h ago (539/539 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | otc-983249-13684 | 983249 | serial2 | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch_tt | qsphi_arch_tt | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_q01_arch_tt | qsphi_q01_arch_tt | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0b0dd77035 | seamrev_0b0dd77035 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_4178394_ff_54645 | so_4178394_ff_54645 | sta | 0.7 | last meaningful line 0.1 h ago (2102/2102 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_4178394_tt_54645 | so_4178394_tt_54645 | sta | 0.7 | last meaningful line 0.1 h ago (2155/2155 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_651102_ff_20567 | so_651102_ff_20567 | sta | 0.4 | last meaningful line 0.2 h ago (930/930 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_651102_tt_20567 | so_651102_tt_20567 | sta | 0.4 | last meaningful line 0.2 h ago (930/930 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_runs_sample4_rt_tiles_t15_12 | tiles_runs_sample4_rt_tiles_t15_12 | drt | 0.1 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-2193888 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2257851 | hd_lep0N | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | tt_setup_repair | 6.2 | repair_TNS best 53253.6 last 53253.6 rows 2390 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (1183/1200 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (8889/8889 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 6.1 | last meaningful line 0.6 h ago (435/435 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 6.1 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | ot-rb-2062426-0-check | ot-rb-2062426-0-check | check | 0.3 | last meaningful line 0.0 h ago (2526/2526 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2219085-16823 | 2219085 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2377077-10161 | 2377077 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2377485-8347 | 2377485 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2404102-29450 | 2404102 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2439667-23924 | 2439667 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2453163-7206 | 2453163 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 2.7 | last meaningful line 0.2 h ago (668/668 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 1.5 | last meaningful line 1.5 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | seamrev_48b943be1a | seamrev_48b943be1a | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_1941314_pg_92767 | so_1941314_pg_92767 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.4 | last meaningful line 0.2 h ago (230/230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_TT | 0.9 | last meaningful line 0.3 h ago (1552/1552 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 6.6 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 3.2 | last meaningful line 0.8 h ago (405/1418 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.8 | last meaningful line 2.8 h ago (53/53 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.4 | last meaningful line 2.0 h ago (76/76 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 5.0 | last meaningful line 0.2 h ago (402811/402811 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 3.4 | last meaningful line 0.2 h ago (2542/2542 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 0.4 | last meaningful line 0.1 h ago (2763/2763 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-3786990-0-check | ot-rb-3786990-0-check | check | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-68209-0-check | ot-rb-68209-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-68853-0-check | ot-rb-68853-0-check | check | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-70956-0-check | ot-rb-70956-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 5.4 |  | NO-DATA: no log found |  |
| intel2 | otc-3086070-6141 | 3086070 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| intel2 | otc-3141680-7501 | 3141680 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-4090352-10353 | 4090352 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-4165054-20364 | 4165054 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-4166690-26934 | 4166690 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-4169018-18375 | 4169018 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | lb_1995_1995 | 2.8 | last meaningful line 2.0 h ago (227/227 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_3467816_ff_58730 | so_3467816_ff_58730 | sta | 0.3 | last meaningful line 0.0 h ago (1299/1299 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_3467816_tt_58730 | so_3467816_tt_58730 | sta | 0.3 | last meaningful line 0.0 h ago (1322/1322 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.4 | last meaningful line 3.3 h ago (410/1419 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.6 | last meaningful line 3.5 h ago (414/1423 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 1.8 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.5897 last 0.5897 rows 31 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 5.9 | overflow best 0.5734 last 0.729 rows 54 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (6743/6743 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 6.3 | last meaningful line 2.8 h ago (436/1457 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 68.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2085304-2-check_digest | ot-rb-2085304-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-2174700-1-check_digest | ot-rb-2174700-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-2449862-1-check_digest | ot-rb-2449862-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-2463024-0-check | ot-rb-2463024-0-check | check | 0.4 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-2769986-0-check | ot-rb-2769986-0-check | check | 0.3 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | ot-rb-536016-3-check_gaps | ot-rb-536016-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1165187-31319 | 1165187 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1607142-10153 | 1607142 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | deck_pin | 5.3 | last meaningful line 5.2 h ago (1/1 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_2 | 5.2 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | deck_pin | 2.9 | last meaningful line 2.6 h ago (1/1 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-3108179-23827 | 3108179 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-3136303-8990 | 3136303 | otrun | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 4.7 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 4.2 | last meaningful line 0.2 h ago (458/458 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | seamrev_dffd5342fd | seamrev_dffd5342fd | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_1633371_short_1aaa5b470a | so_1633371_short_1aaa5b470a | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1905844_ff_27061 | so_1905844_ff_27061 | sta | 0.8 | last meaningful line 0.1 h ago (789/789 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1905844_tt_27061 | so_1905844_tt_27061 | sta | 0.8 | last meaningful line 0.1 h ago (800/800 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 0.4 | last meaningful line 0.1 h ago (1515/1515 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 0.4 | last meaningful line 0.1 h ago (1518/1518 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_3488086_pg_11653 | so_3488086_pg_11653 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_503396_ff_66031 | so_503396_ff_66031 | sta | 1.6 | last meaningful line 0.2 h ago (104245/104245 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_503396_tt_66031 | so_503396_tt_66031 | sta | 1.6 | last meaningful line 0.2 h ago (104277/104277 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | tiles_runs_sample4_rt_tiles_t14_12 | tiles_runs_sample4_rt_tiles_t14_12 | drt | 0.1 | last meaningful line 0.0 h ago (790/790 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pvb11188eb_bm | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_1090379_short_c5f606b6d8 | so_1090379_short_c5f606b6d8 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r2__t1__clce45cab5__pvb3258867_abs | s81dk_col_h9_r2__t1 | slice_station__t40__clc8fb2c8c | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593 | s2eco-dp_col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef_abs | s81dk_col_h9_r0_p4__t1 | col_h9_r1__t1__cl49d7a23e__pv11c696bc | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 9.3 | last meaningful line 0.9 h ago (835635/835635 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 7.4 | last meaningful line 0.1 h ago (724/724 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_pv_v3-3594824 | kv3_pv_v3 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 10.9 | last meaningful line 0.4 h ago (737/737 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 6.3 | last meaningful line 0.2 h ago (518/518 lines) | PROGRESS: log still growing |  |

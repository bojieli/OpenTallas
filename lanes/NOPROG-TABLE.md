# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 137, 'NO-DATA': 29, 'KEEP': 6, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 22.6 | drt_violations best 1112 last 1617 rows 20 | before-window best 1537, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.7727 last 0.7884 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 6.6 | overflow best 0.2655 last 0.527 rows 421 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-1524471 | kv3_bb_hg_EN_0__1 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (329/330 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 2.9 | drt_violations best 17705 last 17705 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (420/421 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 5.9 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 7.9 | overflow best 0.9782 last 0.9782 rows 5 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | tt_setup_repair_grt | 3.6 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-735044 | ot_s81sl_leaf__t2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8611/8611 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | generate_abstract | 7.7 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 2.9 | drt_violations best 141078 last 141078 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.7615 last 0.7615 rows 24 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-2559197 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvdk_kv3_sys_c_abs | kvdk_kv3_sys_c_abs | kv3_sys_c | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvt_path_kv3_hgi_v4 | kvt_path_kv3_hgi_v4 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 2.0 | last meaningful line 0.2 h ago (15374/15374 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-1604685-22705 | 1604685 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1710306-15905 | 1710306 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2560043-32144 | 2560043 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2854386-32762 | 2854386 | tt_setup_repair_grt | 0.0 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-421491-9394 | 421491 | route | 1.4 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-439887-10076 | 439887 | route | 1.4 | last meaningful line 0.1 h ago (404/404 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | so_1853568_ff_91766 | so_1853568_ff_91766 | sta | 0.6 | last meaningful line 0.0 h ago (2107/2107 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_1853568_tt_91766 | so_1853568_tt_91766 | sta | 0.6 | last meaningful line 0.0 h ago (1821/1821 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-2624211 | cbn_q00 | tt_setup_repair | 1.0 | repair_TNS best 374317 last 374317 rows 101 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-3423275 | glue | 5_2_route | 0.5 | last meaningful line 0.1 h ago (342/343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kit-30100 | kit | 4_1_cts | 0.0 | last meaningful line -0.0 h ago (262/262 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_hg_ES_3__2-3811009 | kv3_bb_hg_ES_3__2 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-3162366 | kv3_pv_v3 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (11481/11481 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2861076 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v7e-2591845 | kv3_pv_v7e | 2_1_floorplan | 1.0 | last meaningful line 0.1 h ago (296/296 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 6_report | 3.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 1.9 | last meaningful line 0.2 h ago (548/548 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 70.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-canary-30094 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-3-check_gaps | ot-rb-2182879-3-check_gaps | check_gaps | 1.2 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | ot-rb-2299891-0-check | ot-rb-2299891-0-check | check | 1.3 | last meaningful line 0.0 h ago (21114/21114 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | ot-rb-3364487-0-check | ot-rb-3364487-0-check | check | 0.5 | last meaningful line 0.2 h ago (207536/207536 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | ot-rb-3615172-0-check | ot-rb-3615172-0-check | check | 0.4 | last meaningful line 0.1 h ago (16623/16623 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 2.1 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2077072-9444 | 2077072 | route | 1.5 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 4.2 | last meaningful line 0.1 h ago (699/699 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-3350614-10930 | 3350614 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3390312-19581 | 3390312 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3839066-15877 | 3839066 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-4161090-26047 | 4161090 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2242777_ff_18705 | so_2242777_ff_18705 | sta | 1.3 | last meaningful line 0.2 h ago (80502/80502 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_2242777_tt_18705 | so_2242777_tt_18705 | sta | 1.3 | last meaningful line 0.2 h ago (80514/80514 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_2390111_ff_45822 | so_2390111_ff_45822 | sta | 1.2 | last meaningful line 0.8 h ago (74573/74573 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_2390111_tt_45822 | so_2390111_tt_45822 | sta | 1.2 | last meaningful line 0.8 h ago (74596/74596 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | so_3749258_ff_21844 | so_3749258_ff_21844 | sta | 0.3 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3749258_tt_21844 | so_3749258_tt_21844 | sta | 0.3 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3802305_ff_15448 | so_3802305_ff_15448 | sta | 0.2 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3802305_tt_15448 | so_3802305_tt_15448 | sta | 0.2 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1135923 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-227900 | dsdv_slice_c1x_C__t9 | 4_1_cts | 1.2 | repair_Violations best 15531 last 15531 rows 36 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-hd_lep0N-400733 | hd_lep0N | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (10853/10853 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-760321 | kv3_bb_hg_WS_3__2 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (285/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 2.5 | drt_violations best 14866 last 14866 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 3_3_place_gp | 3.9 | overflow best 0.4282 last 0.4466 rows 11 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-515075 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-219245 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.2 | repair_Violations best 360 last 360 rows 81 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 6.0 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 69.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-722357-0-check | ot-rb-722357-0-check | check | 0.7 | last meaningful line 0.0 h ago (6182/6182 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1234413-12876 | 1234413 | lb_997_997 | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-920141-9674 | 920141 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_1052106_short_e27a4a4b96 | so_1052106_short_e27a4a4b96 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 3.4 | drt_violations best 14576 last 14576 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 4.3 | drt_violations best 1207 last 1207 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-3680561 | kv3_bb_hgi_WN_0__1 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-3874746 | kv3_bb_pc_ES_4__3 | 5_2_route | 0.6 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-3885812 | kv3_bb_pc_WN_0__1 | 5_2_route | 0.6 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-3903826 | kv3_bb_pc_WS_4__3 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_5_place_dp | 8.4 | last meaningful line 0.3 h ago (166/166 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-2664090 | kv3_pv_v5e | 3_3_place_gp | 1.1 | overflow best 0.5352 last 0.5352 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7-3214106 | kv3_pv_v7 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6952 last 0.6952 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 3_3_place_gp | 2.6 | overflow best 0.0997 last 0.0997 rows 47 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | ot-rb-752316-0-check | ot-rb-752316-0-check | check | 0.1 | last meaningful line 0.1 h ago (2947/2947 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-234214-24243 | 234214 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3880709-27412 | 3880709 | run | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3996671-22635 | 3996671 | run | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-4083272-21918 | 4083272 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-758364-23082 | 758364 | p1 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-839343-21475 | 839343 | make | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-901773-23023 | 901773 | w0 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.9 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_103cd49a12 | seamrev_103cd49a12 | check | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3209834_short_a0a3c82108 | so_3209834_short_a0a3c82108 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3220900_ff_39000 | so_3220900_ff_39000 | sta | 0.9 | last meaningful line 0.1 h ago (38745/38745 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3220900_tt_39000 | so_3220900_tt_39000 | sta | 0.9 | last meaningful line 0.1 h ago (38761/38761 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_3613966_pg_28844 | so_3613966_pg_28844 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_489046_short_ffbce93a28 | so_489046_short_ffbce93a28 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_runs_sample5_rt_tiles_t12_3 | tiles_runs_sample5_rt_tiles_t12_3 | drt | 0.3 | last meaningful line 0.0 h ago (902/902 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | selrange | 3.1 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (1099/1099 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | macros_only_3 | 2.4 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_2_route | 6.4 | last meaningful line 0.3 h ago (766/766 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-68066 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.3 last 0.3 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_su_c-566493 | sle_su_c | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | pregrt_ff_hold | 8.0 | repair_TNS best 263632 last 263632 rows 2293 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | pregrt_ff_hold | 4.7 | last meaningful line 0.0 h ago (1098/1098 lines) | YOUNG: evidence 0.5 h < 2.5 h |  |
| epyc9 | ot-rb-877178-0-check | ot-rb-877178-0-check | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 4.4 | last meaningful line 0.2 h ago (730/730 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 3.3 | last meaningful line 3.2 h ago (10/10 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-512953-15450 | 512953 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_81f0610e11 | seamrev_81f0610e11 | check | 0.8 | last meaningful line 0.7 h ago (183/183 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_FF | 2.7 | last meaningful line 0.1 h ago (3095/3095 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | ot-rb-1735842-0-check | ot-rb-1735842-0-check | check | 1.2 | last meaningful line 0.5 h ago (11170/11170 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ot-rb-1745010-0-check | ot-rb-1745010-0-check | check | 1.2 | last meaningful line 0.0 h ago (207788/207788 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ot-rb-2431787-1-check_digest | ot-rb-2431787-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 2.2 | last meaningful line 0.1 h ago (2777/2777 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | ot-rb-338045-0-check | ot-rb-338045-0-check | check | 0.2 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-362073-0-check | ot-rb-362073-0-check | check | 0.2 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-488535-0-check | ot-rb-488535-0-check | check | 0.2 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-595380-0-check | ot-rb-595380-0-check | check | 0.2 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 7.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1702917-14448 | 1702917 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3086070-6141 | 3086070 | merged_0 | 2.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3799495-2482 | 3799495 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | macros_only_0 | 1.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | lb_1995_1995 | 4.5 | last meaningful line 3.8 h ago (227/227 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-804086 | s2eco-dp_ot_s81sl_leaf__t2 | route | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | s81dk_ot_s81sl_leaf__t31_abs | s81dk_ot_s81sl_leaf__t31_abs | ot_s81sl_leaf__t31 | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3467816_short_70fb7201a3 | so_3467816_short_70fb7201a3 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 3.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-78774 | dsdv_slice_c1x_C__t7 | 4_1_cts | 1.1 | repair_Violations best 5339 last 5339 rows 18 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 4.0 | last meaningful line 0.0 h ago (440/440 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-2038529 | kv3_pv_v3e | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9256 last 0.9256 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t30-3799251 | ot_s81sl_leaf__t30 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1896/1896 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-1382041 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (1304/1304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 70.2 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hgi | kvt_path_kv3_hgi | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hroot | kvt_path_kv3_hroot | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hub_Ei | kvt_path_kv3_hub_Ei | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-4091311-0-check | ot-rb-4091311-0-check | check | 1.3 | last meaningful line 0.2 h ago (15361/15361 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-911826-0-check | ot-rb-911826-0-check | check | 0.7 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-1063386-26541 | 1063386 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_1 | 7.1 | last meaningful line 0.0 h ago (701/701 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2140075-19152 | 2140075 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | merged_1 | 6.9 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 6.5 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | macros_only_1 | 1.6 | last meaningful line 0.1 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-52624-17698 | 52624 | check | 1.2 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-956264-34 | 956264 | lb_1995_1995 | 0.7 | last meaningful line 0.5 h ago (117/117 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 4.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 5.9 | last meaningful line 0.1 h ago (1698/1698 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | seamrev_360a44bc8a | seamrev_360a44bc8a | check | 0.9 | last meaningful line 0.8 h ago (163/163 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | seamrev_4052dd2d8c | seamrev_4052dd2d8c | regrid3 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | seamrev_903368b7a1 | seamrev_903368b7a1 | regrid3 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | seamrev_9bc8e090ae | seamrev_9bc8e090ae | check | 0.6 | last meaningful line 0.6 h ago (117/117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_fc17d56e82 | seamrev_fc17d56e82 | regrid3 | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_1287707_ff_11759 | so_1287707_ff_11759 | sta | 0.5 | last meaningful line 0.1 h ago (1873/1873 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1287707_tt_11759 | so_1287707_tt_11759 | sta | 0.5 | last meaningful line 0.1 h ago (1895/1895 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_1699774_ff_30191 | so_1699774_ff_30191 | sta | 0.3 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_1699774_tt_30191 | so_1699774_tt_30191 | sta | 0.3 | last meaningful line 0.0 h ago (735/735 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_2468120_pg_1634 | so_2468120_pg_1634 | pg_check | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3873869_ff_52990 | so_3873869_ff_52990 | sta | 1.4 | last meaningful line 0.1 h ago (85355/85355 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | so_3873869_tt_52990 | so_3873869_tt_52990 | sta | 1.4 | last meaningful line 0.1 h ago (85380/85380 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6_a1 | tiles_runs_sample5_rt_tiles_t14_6_a1 | drt | 0.3 | last meaningful line 0.0 h ago (986/986 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1237774-24645 | 1237774 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_694639_ff_64463 | so_694639_ff_64463 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_694639_tt_64463 | so_694639_tt_64463 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81dk_col_h9_r2__t1__clc9ad8f7e__pvf079625b_abs | s81dk_col_h9_r2__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 11.1 | last meaningful line 0.8 h ago (835725/835725 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 9.1 | last meaningful line 0.2 h ago (734/734 lines) | PROGRESS: log still growing |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 6.8 | last meaningful line 1.3 h ago (1005/1005 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_pv_v3-585389 | kv3_pv_v3 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 6.6 | last meaningful line 4.0 h ago (1540/2553 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 3.2 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 7.8 | last meaningful line 0.6 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 7.8 | last meaningful line 0.2 h ago (487/487 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 12.7 | last meaningful line 0.4 h ago (741/741 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 8.4 | drt_violations best 4 last 4 rows 14 | before-window best 70011, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 6.8 | last meaningful line 1.9 h ago (402811/402811 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.1 | last meaningful line 5.0 h ago (410/1423 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-glue-4093749 | glue | pregrt_ff_hold | 8.3 | repair_TNS best 0 last 0 rows 118 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel3 | dpkit-kv3_pv_v12-3756971 | kv3_pv_v12 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_pv_v3n-3756816 | kv3_pv_v3n | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | 5_1_grt | 1.7 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 37, 'YOUNG': 150, 'KEEP': 5, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 22.3 | drt_violations best 1112 last 1617 rows 20 | before-window best 1616, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | 5_1_grt | 2.4 | grt rounds 2 overflow 5:8486 -> 10:2022 | GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 6.3 | overflow best 0.2655 last 0.2928 rows 391 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-1524471 | kv3_bb_hg_EN_0__1 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (291/305 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 2.5 | last meaningful line 0.3 h ago (327/328 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 2.7 | drt_violations best 17705 last 17705 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (418/419 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 5.7 | last meaningful line 0.0 h ago (485/485 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 7.6 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (1868/1868 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-735044 | ot_s81sl_leaf__t2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7286/7286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 6_report | 7.4 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 2.7 | drt_violations best 141078 last 141078 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.7841 last 0.7841 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvt_hubCpath_ff | kvt_hubCpath_ff | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | kvt_hubCpath_tt | kvt_hubCpath_tt | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | kvt_path_kv3_hgi_v4 | kvt_path_kv3_hgi_v4 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 1.8 | last meaningful line 0.2 h ago (15372/15372 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-1604685-22705 | 1604685 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1710306-15905 | 1710306 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1925765-30780 | 1925765 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-2410327-8292 | 2410327 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2410563-5636 | 2410563 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2414741-9042 | 2414741 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2419130-26669 | 2419130 | job | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-421491-9394 | 421491 | route | 1.2 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-439887-10076 | 439887 | route | 1.2 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | so_1749178_ff_3941 | so_1749178_ff_3941 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_1749178_tt_3941 | so_1749178_tt_3941 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | so_1853568_ff_91766 | so_1853568_ff_91766 | sta | 0.3 | last meaningful line 0.1 h ago (937/937 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_1853568_tt_91766 | so_1853568_tt_91766 | sta | 0.3 | last meaningful line 0.1 h ago (944/944 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-2624211 | cbn_q00 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (6627/6627 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 4.5 | last meaningful line 0.3 h ago (500/500 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-glue-3423275 | glue | 5_2_route | 0.3 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_hg_ES_3__2-3811009 | kv3_bb_hg_ES_3__2 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-3162366 | kv3_pv_v3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (10714/10714 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2861076 | kv3_pv_v3e | 2_3_floorplan_tapcell | 0.6 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v7e-2591845 | kv3_pv_v7e | 1_synth | 0.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_3_fillcell | 2.8 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 1.7 | last meaningful line 0.1 h ago (546/546 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 69.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-3-check_gaps | ot-rb-2182879-3-check_gaps | check_gaps | 1.0 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ot-rb-2299891-0-check | ot-rb-2299891-0-check | check | 1.0 | last meaningful line 1.0 h ago (20868/20868 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | ot-rb-3364487-0-check | ot-rb-3364487-0-check | check | 0.3 | last meaningful line 0.1 h ago (180357/180357 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ot-rb-3615172-0-check | ot-rb-3615172-0-check | check | 0.1 | last meaningful line 0.0 h ago (16497/16497 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 1.8 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2077072-9444 | 2077072 | route | 1.2 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2325938-20989 | 2325938 | run | 1.0 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 3.9 | last meaningful line 0.2 h ago (695/695 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-3350614-10930 | 3350614 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3390312-19581 | 3390312 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2242777_ff_18705 | so_2242777_ff_18705 | sta | 1.1 | last meaningful line 0.0 h ago (80502/80502 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_2242777_tt_18705 | so_2242777_tt_18705 | sta | 1.1 | last meaningful line 0.0 h ago (80514/80514 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_2390111_ff_45822 | so_2390111_ff_45822 | sta | 1.0 | last meaningful line 0.5 h ago (74573/74573 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_2390111_tt_45822 | so_2390111_tt_45822 | sta | 1.0 | last meaningful line 0.5 h ago (74596/74596 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_3749258_ff_21844 | so_3749258_ff_21844 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3749258_tt_21844 | so_3749258_tt_21844 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (423/425 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-227900 | dsdv_slice_c1x_C__t9 | 4_1_cts | 0.9 | repair_Violations best 15531 last 15531 rows 36 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-400733 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (10675/10675 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-760321 | kv3_bb_hg_WS_3__2 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 2.2 | drt_violations best 14866 last 14866 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 3_3_place_gp | 3.6 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-515075 | kv3_pv_v1n | 2_1_floorplan | 0.6 | last meaningful line 0.3 h ago (401/401 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-585389 | kv3_pv_v3 | 5_1_grt | 0.5 | last meaningful line 0.3 h ago (325/325 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-219245 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.9 | repair_Violations best 424 last 424 rows 68 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 6.4 | last meaningful line 3.7 h ago (1540/2553 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 5.8 | last meaningful line 0.6 h ago (431/431 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 69.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 10.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-722357-0-check | ot-rb-722357-0-check | check | 0.4 | last meaningful line 0.0 h ago (6170/6170 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 6.2 | last meaningful line 6.1 h ago (1/1 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc14 | otc-792134-11177 | 792134 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-920141-9674 | 920141 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 4.8 | last meaningful line 0.1 h ago (155144/155144 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | so_670034_short_e27a4a4b96 | so_670034_short_e27a4a4b96 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dhp_rt_t15_5_a2_cmp | dhp_rt_t15_5_a2_cmp | drt | 0.0 | last meaningful line 0.0 h ago (995/995 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 2.9 | last meaningful line 0.3 h ago (327/328 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 3.8 | drt_violations best 14277 last 14277 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-3680561 | kv3_bb_hgi_WN_0__1 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | generate_abstract | 3.9 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-3874746 | kv3_bb_pc_ES_4__3 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-3885812 | kv3_bb_pc_WN_0__1 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-3903826 | kv3_bb_pc_WS_4__3 | 5_2_route | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_5_place_dp | 7.9 | last meaningful line 0.2 h ago (83/83 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-2664090 | kv3_pv_v5e | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-3214106 | kv3_pv_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 3_3_place_gp | 2.1 | overflow best 0.33 last 0.33 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.8 | repair_Violations best 109591 last 109591 rows 113 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | kvdk_kv3_pc_v1__cl7f648944__r8e7d31598_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8e7d31598 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvdk_kv3_pc_v3_bm | kvdk_kv3_pc_v3_bm | kv3_pc_v1__cl7f648944__r8e7d31598 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3230784-1-check_digest | ot-rb-3230784-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3880709-27412 | 3880709 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3996671-22635 | 3996671 | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4002871-2317 | 4002871 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 8.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 7.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_5a5b8e4e1a | seamrev_5a5b8e4e1a | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2265675_short_76765eae96 | so_2265675_short_76765eae96 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3209834_ff_72963 | so_3209834_ff_72963 | sta | 0.4 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3209834_tt_72963 | so_3209834_tt_72963 | sta | 0.4 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3220900_ff_39000 | so_3220900_ff_39000 | sta | 0.4 | last meaningful line 0.0 h ago (3026/3026 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3220900_tt_39000 | so_3220900_tt_39000 | sta | 0.4 | last meaningful line 0.0 h ago (3042/3042 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3613966_ff_28844 | so_3613966_ff_28844 | reg_fanout | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3613966_tt_28844 | so_3613966_tt_28844 | reg_fanout | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3844211_short_ec12b82834 | so_3844211_short_ec12b82834 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tfreach-kvdock | tfreach-kvdock | verify3 | 1.1 | last meaningful line 0.6 h ago (8/8 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2076178 | cbf_q00_s2 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (2026/2053 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 2.8 | last meaningful line 1.2 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 2.9 | drt_violations best 17045 last 17045 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | postcts_gate_TT | 10.9 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (1086/1086 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 54.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-518295-28167 | 518295 | route | 2.0 | last meaningful line 0.2 h ago (551/551 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | macros_only_0 | 2.2 | last meaningful line 0.0 h ago (875/875 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (766/766 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3273464 | hd_lep0N | 3_4_place_resized | 1.0 | repair_Remaining best 230886 last 230886 rows 47 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-68066 | hd_lep0N | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | pregrt_ff_hold | 7.7 | repair_TNS best 501371 last 501371 rows 1541 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | kvdk_kv3_hgi_v3_abs | kvdk_kv3_hgi_v3_abs | kv3_hgi_v3 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hgi_v5_abs | kvdk_kv3_hgi_v5_abs | kv3_hgi_v3 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2776765-25555 | 2776765 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 4.2 | last meaningful line 0.2 h ago (728/728 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 3.0 | last meaningful line 3.0 h ago (10/10 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | seamrev_81f0610e11 | seamrev_81f0610e11 | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3843127_short_c5742f7254 | so_3843127_short_c5742f7254 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (3089/3089 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.3 | last meaningful line 4.3 h ago (53/53 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | ot-rb-1666523-2-check_gaps | ot-rb-1666523-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-1735842-0-check | ot-rb-1735842-0-check | check | 1.0 | last meaningful line 0.5 h ago (11169/11169 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-1745010-0-check | ot-rb-1745010-0-check | check | 1.0 | last meaningful line 0.3 h ago (207672/207672 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-2431787-0-check | ot-rb-2431787-0-check | check | 0.8 | last meaningful line 0.1 h ago (262/262 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 1.9 | last meaningful line 0.2 h ago (2775/2775 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 6.9 |  | NO-DATA: no log found |  |
| intel2 | otc-1702917-14448 | 1702917 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2941927-8037 | 2941927 | lb_997_997 | 0.6 | last meaningful line 0.5 h ago (113/113 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3086070-6141 | 3086070 | merged_0 | 1.9 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3799495-2482 | 3799495 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | macros_only_0 | 1.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | - | 4.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | so_3467816_short_70fb7201a3 | so_3467816_short_70fb7201a3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_536212_short_e8f56012eb | so_536212_short_e8f56012eb | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 3.3 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-78774 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.9 | repair_Violations best 5339 last 5339 rows 18 | YOUNG: stage 0.8 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 3.7 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | pregrt_ff_hold | 8.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t30-3799251 | ot_s81sl_leaf__t30 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (1402/1870 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (203/203 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-1382041 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 69.9 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hgi | kvt_path_kv3_hgi | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hroot | kvt_path_kv3_hroot | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-351104-1-check_digest | ot-rb-351104-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-4091311-0-check | ot-rb-4091311-0-check | check | 1.0 | last meaningful line 0.2 h ago (15359/15359 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | ot-rb-911826-0-check | ot-rb-911826-0-check | check | 0.5 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1063386-26541 | 1063386 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1698531-6304 | 1698531 | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_1 | 6.8 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 2.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | merged_0 | 6.7 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 6.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | deck_pin | 1.3 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-3850049-16560 | 3850049 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-52624-17698 | 52624 | check | 0.9 | last meaningful line 0.8 h ago (132/132 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-956264-34 | 956264 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 3.8 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 5.7 | last meaningful line 0.0 h ago (1503/1503 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | seamrev_360a44bc8a | seamrev_360a44bc8a | check | 0.6 | last meaningful line 0.5 h ago (163/163 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_4052dd2d8c | seamrev_4052dd2d8c | regrid3 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_903368b7a1 | seamrev_903368b7a1 | regrid3 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_9bc8e090ae | seamrev_9bc8e090ae | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_fc17d56e82 | seamrev_fc17d56e82 | regrid3 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1287707_ff_11759 | so_1287707_ff_11759 | sta | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1287707_tt_11759 | so_1287707_tt_11759 | sta | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1575271_ff_65251 | so_1575271_ff_65251 | sta | 0.1 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1575271_tt_65251 | so_1575271_tt_65251 | sta | 0.1 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_1699774_ff_30191 | so_1699774_ff_30191 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1699774_tt_30191 | so_1699774_tt_30191 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 1.9 | last meaningful line 0.2 h ago (118834/118834 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 1.9 | last meaningful line 0.2 h ago (118842/118842 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | so_3873869_ff_52990 | so_3873869_ff_52990 | sta | 1.1 | last meaningful line 0.3 h ago (2266/2266 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_3873869_tt_52990 | so_3873869_tt_52990 | sta | 1.1 | last meaningful line -0.0 h ago (8372/8372 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6_a1 | tiles_runs_sample5_rt_tiles_t14_6_a1 | drt | 0.1 | last meaningful line 0.0 h ago (760/760 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3752603-8849 | 3752603 | extract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-854060-27424 | 854060 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2887191-27241 | 2887191 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 10.8 | last meaningful line 0.5 h ago (835725/835725 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 8.9 | last meaningful line 0.3 h ago (732/732 lines) | PROGRESS: log still growing |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 6.5 | last meaningful line 1.0 h ago (1005/1005 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5-788166 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 34 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | pregrt_ff_hold | 4.4 | repair_TNS best 0 last 0 rows 485 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 7.6 | last meaningful line 0.4 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 7.6 | last meaningful line 0.6 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 12.4 | last meaningful line 0.2 h ago (741/741 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 8.1 | drt_violations best 64 last 64 rows 9 | before-window best 70011, window best 64 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 6.5 | last meaningful line 1.6 h ago (402811/402811 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 7.8 | last meaningful line 0.0 h ago (1234/1234 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 6.9 | last meaningful line 4.8 h ago (410/1423 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v12-3756971 | kv3_pv_v12 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_pv_v3n-3756816 | kv3_pv_v3n | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

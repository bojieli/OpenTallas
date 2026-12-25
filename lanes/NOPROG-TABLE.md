# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-DATA': 39, 'YOUNG': 157, 'KEEP': 5, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 22.1 | drt_violations best 1112 last 1627 rows 19 | before-window best 1831, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 6.1 | overflow best 0.2655 last 0.3831 rows 359 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-1524471 | kv3_bb_hg_EN_0__1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (325/326 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 2.4 | last meaningful line 0.2 h ago (318/319 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (416/417 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 5.4 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 7.4 | last meaningful line 0.0 h ago (673/673 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (1785/1785 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-735044 | ot_s81sl_leaf__t2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 6_report | 7.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (375/376 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.8421 last 0.8421 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1739352 | svc_lo_dsdv_svc_rs__t5 | synth_odb_v | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvt_hubCpath_ff | kvt_hubCpath_ff | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | kvt_hubCpath_tt | kvt_hubCpath_tt | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 1.5 | last meaningful line 0.1 h ago (15370/15370 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1604685-22705 | 1604685 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1710306-15905 | 1710306 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1779836-23620 | 1779836 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1925765-30780 | 1925765 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-421491-9394 | 421491 | route | 0.9 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-439887-10076 | 439887 | route | 0.9 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_1749178_ff_3941 | so_1749178_ff_3941 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1749178_tt_3941 | so_1749178_tt_3941 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1853568_ff_91766 | so_1853568_ff_91766 | sta | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1853568_tt_91766 | so_1853568_tt_91766 | sta | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-2624211 | cbn_q00 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6356/6356 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 4.3 | last meaningful line 0.1 h ago (500/500 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-glue-3423275 | glue | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_hg_ES_3__2-1937428 | kv3_bb_hg_ES_3__2 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-3162366 | kv3_pv_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2861076 | kv3_pv_v3e | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v7e-2591845 | kv3_pv_v7e | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_3_fillcell | 2.5 | last meaningful line 0.3 h ago (25/25 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 1.4 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 69.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-3-check_gaps | ot-rb-2182879-3-check_gaps | check_gaps | 0.7 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ot-rb-2299891-0-check | ot-rb-2299891-0-check | check | 0.8 | last meaningful line 0.7 h ago (20868/20868 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | ot-rb-3364487-0-check | ot-rb-3364487-0-check | check | 0.0 | last meaningful line 0.0 h ago (69033/69033 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 1.6 | last meaningful line 0.0 h ago (478/478 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-2077072-9444 | 2077072 | route | 1.0 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2325938-20989 | 2325938 | run | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 3.7 | last meaningful line 0.1 h ago (693/693 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2705931-31877 | 2705931 | route | 0.4 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3246314-18258 | 3246314 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3350614-10930 | 3350614 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3390312-19581 | 3390312 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1780827_short_b353a1f9b2 | so_1780827_short_b353a1f9b2 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2242777_ff_18705 | so_2242777_ff_18705 | sta | 0.8 | last meaningful line 0.0 h ago (1255/1255 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2242777_tt_18705 | so_2242777_tt_18705 | sta | 0.8 | last meaningful line 0.0 h ago (980/980 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_2390111_ff_45822 | so_2390111_ff_45822 | sta | 0.7 | last meaningful line 0.2 h ago (74573/74573 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2390111_tt_45822 | so_2390111_tt_45822 | sta | 0.7 | last meaningful line 0.2 h ago (74596/74596 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (423/425 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-227900 | dsdv_slice_c1x_C__t9 | 4_1_cts | 0.7 | repair_Violations best 15531 last 15531 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-hd_lep0N-400733 | hd_lep0N | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (10525/10526 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-760321 | kv3_bb_hg_WS_3__2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (327/328 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 3_1_place_gp_skip_io | 3.4 | overflow best 0.2782 last 0.2782 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-515075 | kv3_pv_v1n | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-585389 | kv3_pv_v3 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5-788166 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-219245 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.7 | repair_Violations best 803 last 803 rows 42 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 6.1 | last meaningful line 3.5 h ago (1540/2553 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 5.5 | last meaningful line 0.4 h ago (431/431 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 69.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 5.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 10.2 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-722357-0-check | ot-rb-722357-0-check | check | 0.2 | last meaningful line 0.0 h ago (6039/6039 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | shorts | 6.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-768430-13097 | 768430 | leg_pre | 0.1 | last meaningful line 0.0 h ago (201435/201435 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-792134-11177 | 792134 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 4.6 | last meaningful line 0.2 h ago (154017/154017 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 4.6 | last meaningful line -0.0 h ago (118933/118933 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 5.0 | last meaningful line 0.1 h ago (155143/155143 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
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
| epyc8 | dpkit-cbf_q00_s2-2076178 | cbf_q00_s2 | 3_3_place_gp | 0.9 | overflow best 0.1396 last 0.1396 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (1993/1993 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 2.7 | drt_violations best 17045 last 17045 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | postcts_gate_FF | 10.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (384/1063 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 54.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-518295-28167 | 518295 | route | 1.8 | last meaningful line 0.2 h ago (549/549 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | macros_only_1 | 1.9 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch2_tt | qsphi_arch2_tt | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_arch_ff_ff | qsphi_arch_ff_ff | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_4178394_pg_54645 | so_4178394_pg_54645 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_651102_ff_20567 | so_651102_ff_20567 | sta | 1.7 | last meaningful line 0.3 h ago (110816/110816 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | so_651102_tt_20567 | so_651102_tt_20567 | sta | 1.7 | last meaningful line 0.3 h ago (110869/110869 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t21_25 | tiles_runs_sample5_rt_tiles_t21_25 | drt | 0.7 | last meaningful line 0.0 h ago (1661/1661 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3273464 | hd_lep0N | 3_3_place_gp | 0.8 | overflow best 0.4985 last 0.4985 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-68066 | hd_lep0N | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | pregrt_ff_hold | 7.5 | repair_TNS best 711174 last 711174 rows 1071 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | postcts_gate_FF | 5.0 | last meaningful line 0.1 h ago (921/921 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | hold_gate | 4.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-127024-15159 | 127024 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-144370-19253 | 144370 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2776765-25555 | 2776765 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 3.9 | last meaningful line 0.2 h ago (726/726 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-4121032-21776 | 4121032 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4121631-21603 | 4121631 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4122606-14305 | 4122606 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 2.8 | last meaningful line 2.8 h ago (10/10 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | seamrev_81f0610e11 | seamrev_81f0610e11 | check | 0.3 | last meaningful line 0.3 h ago (183/183 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_3843127_pg_60860 | so_3843127_pg_60860 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_FF | 2.2 | last meaningful line 0.1 h ago (1549/1549 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.0 | last meaningful line 4.0 h ago (53/53 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.7 | last meaningful line 3.3 h ago (76/76 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | ot-rb-1029627-0-check | ot-rb-1029627-0-check | check | 1.0 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-1666523-0-check | ot-rb-1666523-0-check | check | 0.8 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | ot-rb-1735842-0-check | ot-rb-1735842-0-check | check | 0.7 | last meaningful line 0.2 h ago (11169/11169 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-1745010-0-check | ot-rb-1745010-0-check | check | 0.7 | last meaningful line 0.1 h ago (207672/207672 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-2431787-0-check | ot-rb-2431787-0-check | check | 0.5 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 1.7 | last meaningful line 0.4 h ago (2773/2773 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1702917-14448 | 1702917 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2941927-8037 | 2941927 | lb_997_997 | 0.3 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3086070-6141 | 3086070 | macros_only_3 | 1.7 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3799495-2482 | 3799495 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| intel2 | otc-756221-27219 | 756221 | - | 4.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | seamrev_0bce8f99fc | seamrev_0bce8f99fc | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | seamrev_3db5ce90bd | seamrev_3db5ce90bd | check | 0.1 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3467816_pg_58730 | so_3467816_pg_58730 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_536212_short_e8f56012eb | so_536212_short_e8f56012eb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 3.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t7-78774 | dsdv_slice_c1x_C__t7 | 4_1_cts | 0.6 | repair_Violations best 19225 last 19230 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.5 | overflow best 0.4883 last 0.5282 rows 62 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | tt_setup_repair | 7.8 | repair_Violations best 5815 last 5815 rows 13 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t30-3799251 | ot_s81sl_leaf__t30 | 5_1_grt | 0.9 | repair_Remaining best 33192 last 33192 rows 109 | YOUNG: stage 0.9 h < 1 h |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 69.7 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hroot | kvt_path_kv3_hroot | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hub_Ei | kvt_path_kv3_hub_Ei | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-351104-0-check | ot-rb-351104-0-check | check | 0.5 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | ot-rb-4091311-0-check | ot-rb-4091311-0-check | check | 0.8 | last meaningful line 0.1 h ago (15352/15352 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | ot-rb-911826-0-check | ot-rb-911826-0-check | check | 0.2 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1063386-26541 | 1063386 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_1 | 6.6 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | lb_997_997 | 1.8 | last meaningful line 1.8 h ago (185/185 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | merged_0 | 6.4 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 6.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | macros_only.clip | 1.1 |  | NO-DATA: empty log |  |
| intel3 | otc-3850049-16560 | 3850049 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | otc-52624-17698 | 52624 | run | 0.7 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-581200-1946 | 581200 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-956264-34 | 956264 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 3.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 5.4 | last meaningful line 0.0 h ago (1217/1217 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel3 | seamrev_360a44bc8a | seamrev_360a44bc8a | check | 0.4 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_4052dd2d8c | seamrev_4052dd2d8c | check | 0.4 | last meaningful line 0.3 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_903368b7a1 | seamrev_903368b7a1 | regrid3 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_9bc8e090ae | seamrev_9bc8e090ae | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_fc17d56e82 | seamrev_fc17d56e82 | regrid3 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 1.7 | last meaningful line -0.0 h ago (81978/81978 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 1.7 | last meaningful line -0.0 h ago (92374/92374 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | so_3873869_ff_52990 | so_3873869_ff_52990 | sta | 0.9 | last meaningful line 0.1 h ago (2266/2266 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_3873869_tt_52990 | so_3873869_tt_52990 | sta | 0.9 | last meaningful line 0.1 h ago (2291/2291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | tiles_runs_sample4_rt_tiles_t14_12_a1 | tiles_runs_sample4_rt_tiles_t14_12_a1 | drt | 0.3 | last meaningful line 0.0 h ago (852/852 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6 | tiles_runs_sample5_rt_tiles_t14_6 | drt | 1.1 | last meaningful line 0.0 h ago (1258/1258 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-854060-27424 | 854060 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2887191-27241 | 2887191 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593 | s2eco-dp_col_h9_r1__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 10.6 | last meaningful line 0.3 h ago (835725/835725 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 8.6 | last meaningful line 0.1 h ago (732/732 lines) | PROGRESS: log still growing |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 6.3 | last meaningful line 0.8 h ago (1005/1005 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | pregrt_ff_hold | 2.1 | repair_TNS best 0 last 0 rows 202 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 7.3 | last meaningful line 0.2 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 7.3 | last meaningful line 0.4 h ago (439/439 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 12.2 | last meaningful line 0.6 h ago (739/739 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 7.9 | drt_violations best 606 last 606 rows 5 | before-window best 70011, window best 606 | PROGRESS: drt_violations improved 99.1 % in window |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 6.3 | last meaningful line 1.4 h ago (402811/402811 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 7.5 | last meaningful line 0.2 h ago (526/526 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 6.6 | last meaningful line 4.5 h ago (410/1423 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v12-3756971 | kv3_pv_v12 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_pv_v3n-3756816 | kv3_pv_v3n | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |

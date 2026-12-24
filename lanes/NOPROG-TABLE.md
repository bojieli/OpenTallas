# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 15:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 163, 'NO-DATA': 39, 'KEEP': 10, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 21.3 | drt_violations best 1112 last 1627 rows 19 | before-window best 2067, window best 1112 | R5 iteration 15 report: 1116 of | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.4 | repair_Violations best 3662 last 3662 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-83537 | dsdv_slice_c1x_C__t10 | selrange | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.3 | overflow best 0.2667 last 0.2823 rows 249 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 3.2 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-2258623 | kv3_bb_hg_EN_0__1 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (320/321 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-3850457 | kv3_bb_hg_EN_0__1 | 3_3_place_gp | 0.6 | overflow best 0.7194 last 0.7296 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (317/318 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_2_route | 1.7 | last meaningful line 0.3 h ago (308/309 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2838006 | kv3_pv_v7 | 5_2_route | 1.2 | last meaningful line 0.3 h ago (412/413 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 4.7 | last meaningful line 2.0 h ago (336/336 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 6.6 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-735044 | ot_s81sl_leaf__t2 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 6.4 | drt_violations best 14900 last 14900 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (367/368 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.3 | last meaningful line 1.0 h ago (815/815 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.4 | overflow best 0.2706 last 0.2706 rows 37 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | kvdk_kv3_hgi_v2__cl2862d491_abs | kvdk_kv3_hgi_v2 | kv3_hgi_v2__cl2862d491 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | kvdk_kv3_pc_v1__cl7f648944__r825eb3cd0_bm | kvdk_kv3_pc_v1 | kv3_hgi_v2__cl2862d491 | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-3631340-0-check | ot-rb-3631340-0-check | check | 0.8 | last meaningful line 0.2 h ago (15360/15360 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3868975-18715 | 3868975 | check | 0.6 | last meaningful line 0.3 h ago (182/182 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-421491-9394 | 421491 | route | 0.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-439887-10076 | 439887 | route | 0.2 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-721066-20949 | 721066 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-749025-9985 | 749025 | apply | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 29.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 29.3 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t1-1498047-2074336 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | dump | 0.2 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 3.5 | overflow best 0.199 last 0.1998 rows 75 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_hg_ES_3__2-1937428 | kv3_bb_hg_ES_3__2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_2_route | 1.8 | drt_violations best 3009 last 3009 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 6.6 | last meaningful line 1.2 h ago (809/809 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | hgiw_v8fix13_F1 | hgiw_v8fix13_F1 | route | 0.7 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 68.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-2-check_digest | ot-rb-2182879-2-check_digest | check_digest | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | ot-rb-2299891-0-check | ot-rb-2299891-0-check | check | 0.0 | last meaningful line 0.0 h ago (20868/20868 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1377131-4093 | 1377131 | route | 0.8 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1678586-12075 | 1678586 | landing | 0.6 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1977166-1333 | 1977166 | route | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2077072-9444 | 2077072 | route | 0.2 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2244205-18085 | 2244205 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2325938-20989 | 2325938 | run | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 2.9 | last meaningful line 0.2 h ago (633/633 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 5.5 | last meaningful line 0.0 h ago (1005/1005 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | so_1505756_ff_83067 | so_1505756_ff_83067 | sta | 0.7 | last meaningful line 0.2 h ago (795/795 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1505756_tt_83067 | so_1505756_tt_83067 | sta | 0.7 | last meaningful line -0.0 h ago (42841/42841 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1780827_ff_45078 | so_1780827_ff_45078 | sta | 0.5 | last meaningful line 0.0 h ago (1014/1014 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_1780827_tt_45078 | so_1780827_tt_45078 | sta | 0.5 | last meaningful line 0.0 h ago (1026/1026 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2242777_ff_18705 | so_2242777_ff_18705 | sta | 0.1 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2242777_tt_18705 | so_2242777_tt_18705 | sta | 0.1 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | selrange | 1.8 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.2 | overflow best 0.5985 last 0.9989 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_3__2-62923 | kv3_bb_hg_WS_3__2 | 2_1_floorplan | 0.1 | repair_Viol best 9782 last 9782 rows 179 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-kv3_bb_hg_WS_4__3-3325508 | kv3_bb_hg_WS_4__3 | 5_2_route | 1.2 | last meaningful line 0.2 h ago (315/316 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.3 h ago (548/548 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-4108425 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (10357/10357 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 5.4 | last meaningful line 2.7 h ago (1540/2551 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 4.8 | last meaningful line 0.2 h ago (429/429 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 68.3 |  | NO-DATA: no log found |  |
| epyc14 | nostalgic_heyrovsky | nostalgic_heyrovsky | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 5.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 9.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3968995-16146 | 3968995 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged_5 | 5.2 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 1.9 | last meaningful line 0.2 h ago (217047/217047 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 3.8 | last meaningful line -0.0 h ago (23701/23701 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 3.8 | last meaningful line 1.3 h ago (5062/5062 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | so_1790319_pg_82424 | so_1790319_pg_82424 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 4.3 | last meaningful line -0.0 h ago (95868/95868 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 4.3 | last meaningful line -0.0 h ago (22719/22719 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 11.6 | last meaningful line 0.5 h ago (780/781 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (319/320 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 3.0 | drt_violations best 14277 last 14277 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (312/313 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 3.1 | drt_violations best 11676 last 11676 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 3.1 | drt_violations best 12108 last 12108 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 3.1 | drt_violations best 13015 last 13015 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 3.0 | drt_violations best 13848 last 13848 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_4_place_resized | 7.2 | last meaningful line 0.2 h ago (762/762 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.2 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.1 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.1 | repair_Violations best 133784 last 133784 rows 91 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | kvdk_kv3_hgi_v2__cle0015330_abs | kvdk_kv3_hgi_v2 | kv3_pc_v1__cl7f648944__r8422a4b86 | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvdk_kv3_pc_v1__cl7f648944__r8422a4b86_abs | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8422a4b86 | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3857453-8683 | 3857453 | run | 1.3 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 6.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_06a76d64ca | seamrev_06a76d64ca | check | 1.0 | last meaningful line 0.8 h ago (128/128 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | seamrev_3423850781 | seamrev_3423850781 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2265675_ff_10011 | so_2265675_ff_10011 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2265675_tt_10011 | so_2265675_tt_10011 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tfreach-kvdock | tfreach-kvdock | verify4 | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_runs_sample5_rt_tiles_t15_5 | tiles_runs_sample5_rt_tiles_t15_5 | drt | 0.4 | last meaningful line 0.0 h ago (1124/1124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2076178 | cbf_q00_s2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | tt_setup_repair | 1.4 | repair_Violations best 15063 last 15084 rows 144 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_2_route | 1.9 | last meaningful line 0.1 h ago (306/307 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 9.9 | last meaningful line 0.1 h ago (1678/1684 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (122/122 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 53.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-1727215-19928 | 1727215 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-518295-28167 | 518295 | route | 1.0 | last meaningful line 0.1 h ago (543/543 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-80812-14595 | 80812 | deck_pin | 1.2 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_q01_arch_tt | qsphi_q01_arch_tt | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_d28a541808 | seamrev_d28a541808 | check | 0.4 | last meaningful line 0.4 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_4178394_ff_54645 | so_4178394_ff_54645 | sta | 1.2 | last meaningful line 0.3 h ago (2108/2108 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_4178394_tt_54645 | so_4178394_tt_54645 | sta | 1.2 | last meaningful line -0.0 h ago (3834/3834 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_651102_ff_20567 | so_651102_ff_20567 | sta | 0.9 | last meaningful line 0.1 h ago (2108/2108 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_651102_tt_20567 | so_651102_tt_20567 | sta | 0.9 | last meaningful line 0.1 h ago (2161/2161 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | tiles_runs_sample4_rt_tiles_t15_12_a1 | tiles_runs_sample4_rt_tiles_t15_12_a1 | drt | 0.2 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t16_22 | tiles_runs_sample5_rt_tiles_t16_22 | drt | 0.1 | last meaningful line 0.0 h ago (611/611 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_runs_sample5_rt_tiles_t24_25 | tiles_runs_sample5_rt_tiles_t24_25 | drt | 0.2 | last meaningful line 0.0 h ago (1071/1071 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (665/665 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2257851 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.5135 last 0.5135 rows 5 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-3273464 | hd_lep0N | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | pregrt_ff_hold | 6.7 | repair_TNS best 1.48203e+06 last 1.48203e+06 rows 65 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | postcts_gate_TT | 4.3 | last meaningful line 0.1 h ago (491/491 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | tt_setup_repair | 3.4 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | kvdk_kv3_pc_v1__cl4ea58a5c__r877307f5d_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl4ea58a5c__r877307f5d | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | kvdk_kv3_pc_v1__cl7f648944__r8f64f1de3_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl4ea58a5c__r877307f5d | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-2062426-0-check | ot-rb-2062426-0-check | check | 0.8 | last meaningful line 0.1 h ago (2536/2536 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2776765-25555 | 2776765 | lb_1995_1995 | 0.3 | last meaningful line 0.3 h ago (185/185 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 3.2 | last meaningful line 0.0 h ago (722/722 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-3315226-5113 | 3315226 | job | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3320176-23443 | 3320176 | job | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3321262-15828 | 3321262 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 2.0 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | seamrev_0e070b860d | seamrev_0e070b860d | check | 0.5 | last meaningful line 0.3 h ago (183/183 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.9 | last meaningful line 0.3 h ago (251/251 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_TT | 1.4 | last meaningful line 0.2 h ago (3100/3100 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 7.1 | drt_violations best 12881 last 12881 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.3 | last meaningful line 3.3 h ago (53/53 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.9 | last meaningful line 2.5 h ago (76/76 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | ot-rb-1029627-0-check | ot-rb-1029627-0-check | check | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-1666523-0-check | ot-rb-1666523-0-check | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 5.5 | last meaningful line 0.6 h ago (402811/402811 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 3.9 | last meaningful line 0.4 h ago (2544/2544 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | ot-rb-3123695-0-check | ot-rb-3123695-0-check | check | 0.9 | last meaningful line 0.3 h ago (2771/2771 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | ot-rb-68209-0-check | ot-rb-68209-0-check | check | 0.6 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | ot-rb-70956-0-check | ot-rb-70956-0-check | check | 0.6 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1250924-6991 | 1250924 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-1581056-9097 | 1581056 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 5.9 |  | NO-DATA: no log found |  |
| intel2 | otc-1640773-10305 | 1640773 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1657103-18129 | 1657103 | job | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3086070-6141 | 3086070 | macros_only_1 | 0.9 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4090352-10353 | 4090352 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | otc-622491-21220 | 622491 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| intel2 | otc-635721-15948 | 635721 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-756221-27219 | 756221 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-sle_su_l1__cl5ea486db-3435442 | s2eco-sle_su_l1 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | so_3467816_ff_58730 | so_3467816_ff_58730 | sta | 0.8 | last meaningful line 0.1 h ago (2269/2269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3467816_tt_58730 | so_3467816_tt_58730 | sta | 0.8 | last meaningful line 0.1 h ago (2291/2291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_536212_ff_41060 | so_536212_ff_41060 | sta | 0.4 | last meaningful line 0.2 h ago (688/688 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_536212_tt_41060 | so_536212_tt_41060 | sta | 0.4 | last meaningful line 0.2 h ago (688/688 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.9 | last meaningful line 3.8 h ago (410/1421 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.1 | last meaningful line 4.0 h ago (414/1425 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | selrange | 2.3 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 2.7 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 6.3 | overflow best 0.2205 last 0.5427 rows 85 | YOUNG: evidence 6.3 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 7.1 | last meaningful line 0.2 h ago (7080/7080 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3756971 | kv3_pv_v12 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-3756816 | kv3_pv_v3n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-ot_s81sl_leaf__t30-3799251 | ot_s81sl_leaf__t30 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3263934 | sle_st_b_v1 | hat_gate_before_TT | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (1605/1605 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 68.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3963254-0-check | ot-rb-3963254-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-4079717-0-check | ot-rb-4079717-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-4091311-0-check | ot-rb-4091311-0-check | check | 0.0 | last meaningful line 0.0 h ago (15102/15102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | merged_0 | 5.8 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2184006-21350 | 2184006 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2386038-25376 | 2386038 | merged_1 | 5.7 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | deck_pin | 3.4 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-3136303-8990 | 3136303 | check | 0.5 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 5.2 |  | NO-DATA: no log found |  |
| intel3 | otc-3508760-10142 | 3508760 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| intel3 | otc-3850049-16560 | 3850049 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-4119539-2226 | 4119539 | leg_after | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 2.8 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 4.7 | last meaningful line 0.1 h ago (466/466 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | seamrev_8ee3ea8d7d | seamrev_8ee3ea8d7d | check | 0.3 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_dffd5342fd | seamrev_dffd5342fd | regrid2 | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_1633371_short_1aaa5b470a | so_1633371_short_1aaa5b470a | scan | 1.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_1905844_ff_27061 | so_1905844_ff_27061 | sta | 1.3 | last meaningful line 0.3 h ago (795/795 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_1905844_tt_27061 | so_1905844_tt_27061 | sta | 1.3 | last meaningful line 0.3 h ago (806/806 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_2468120_ff_1634 | so_2468120_ff_1634 | sta | 0.9 | last meaningful line 0.1 h ago (2603/2603 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_2468120_tt_1634 | so_2468120_tt_1634 | sta | 0.9 | last meaningful line 0.1 h ago (2611/2611 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | so_3488086_short_c0c3f6b522 | so_3488086_short_c0c3f6b522 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | so_3755573_short_4d01da5733 | so_3755573_short_4d01da5733 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3873869_ff_52990 | so_3873869_ff_52990 | sta | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3873869_tt_52990 | so_3873869_tt_52990 | sta | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_503396_short_e1ddaace17 | so_503396_short_e1ddaace17 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | tiles_runs_sample4_rt_tiles_t14_12 | tiles_runs_sample4_rt_tiles_t14_12 | drt | 0.6 | last meaningful line 0.0 h ago (1077/1077 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | tiles_runs_sample5_rt_tiles_t14_6 | tiles_runs_sample5_rt_tiles_t14_6 | drt | 0.4 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pvfd79e8b6_bm | s81dk_col_h9_r2__t1 | col_h9_r2__t1__clce45cab5__pvfd79e8b6 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-144673-5767 | 144673 | - | 0.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | s81dk_col_h9_r1__t1__cl49d7a23e__pv87d52780_bm | s81dk_col_h9_r1__t1 | col_h9_r1__t1__cl49d7a23e__pv87d52780 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81dk_slice_station__t51_abs | s81dk_slice_station__t51_abs | col_h9_r1__t1__cl49d7a23e__pv87d52780 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2887191-27241 | 2887191 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p1__t1__pvb49c16c8_bm | s81dk_col_h9_r0_p1__t1 | col_h9_r1__t1__cl49d7a23e__pv637e5d47 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47_bm | s81dk_col_h9_r0_p3__t1 | col_h9_r1__t1__cl49d7a23e__pv637e5d47 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 9.8 | last meaningful line 0.2 h ago (835637/835637 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 7.9 | last meaningful line 0.2 h ago (726/726 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | 5_1_grt | 1.9 | grt_overflow best 0 last 874 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1205781 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 34 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 6.6 | last meaningful line 0.4 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 6.6 | last meaningful line 0.6 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 11.4 | last meaningful line 0.9 h ago (737/737 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 6.8 | last meaningful line 0.1 h ago (522/522 lines) | PROGRESS: log still growing |  |

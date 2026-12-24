# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 204, 'NO-DATA': 37, 'KEEP': 18, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 18.1 | drt_violations best 1123 last 1123 rows 15 | before-window best 225904, window best 1123 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.4 | overflow best 0.3422 last 0.3422 rows 106 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 1_2_yosys | 2.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | port_bind | 1.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5e-3109748 | kv3_pv_v5e | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (7883/7883 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-3424281 | kv3_pv_v7 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 1.4 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 3.4 | last meaningful line 0.1 h ago (1227/1227 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.5 | overflow best 0.2962 last 0.4137 rows 167 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (356/360 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | postcts_gate_FF | 3.2 | last meaningful line -0.0 h ago (102439/102439 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.1 h ago (763/763 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.2 | repair_Viol best 4031 last 4031 rows 1316 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 3.4 | last meaningful line 0.4 h ago (663/663 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-2702669-3305 | 2702669 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3425092-18148 | 3425092 | check | 0.1 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3485654-2775 | 3485654 | lb_1995_1995 | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | s81dk_serdes__t13_bm | s81dk_serdes__t13_bm | r_g | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 26.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 26.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3033620_pg_72439 | so_3033620_pg_72439 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_runs_sample_rt_tiles_t0_5 | tiles_runs_sample_rt_tiles_t0_5 | drt | 0.1 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 2_1_floorplan | 1.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_phy_WN_0__1-1648158 | kv3_bb_phy_WN_0__1 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_phy_WS_4__3-1678598 | kv3_bb_phy_WS_4__3 | 6_report | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_3_place_gp | 2.2 | overflow best 0.3036 last 0.3036 rows 32 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.5 h ago (769/769 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 7.1 | last meaningful line 1.5 h ago (85/85 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 65.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 1.2 | last meaningful line 0.2 h ago (15363/15363 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | ot-rb-967603-0-check | ot-rb-967603-0-check | check | 0.5 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1008136-32296 | 1008136 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1041170-17958 | 1041170 | parent | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1089406-6744 | 1089406 | defdump | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1089503-5186 | 1089503 | geom_eol | 0.4 | last meaningful line 0.2 h ago (2007/2007 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1441404-10934 | 1441404 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1455559-16659 | 1455559 | geom_eol | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1540520-31672 | 1540520 | route | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1755277-28872 | 1755277 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-220319-3930 | 220319 | merged_7 | 1.0 | last meaningful line -0.0 h ago (425/425 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 4.4 | last meaningful line 0.2 h ago (667/667 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 4.3 | last meaningful line 0.2 h ago (623/623 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 2.0 | last meaningful line 0.2 h ago (650/650 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | s81c911-plant | s81c911-plant | plant | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 0.4 | last meaningful line 0.0 h ago (158633/158633 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1469007_pg_c5742f7254 | so_1469007_pg_c5742f7254 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_260198_ff_3051 | so_260198_ff_3051 | sta | 1.0 | last meaningful line 0.0 h ago (105538/105538 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_260198_tt_3051 | so_260198_tt_3051 | sta | 1.0 | last meaningful line 0.1 h ago (107296/107296 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_nkpad_c49 | so_nkpad_c49 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 1.3 h ago (135/135 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.4701 last 0.4701 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 1_synth | 1.7 | last meaningful line -0.0 h ago (26/26 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | selrange | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 7.3 | last meaningful line 1.5 h ago (60/60 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_3_place_gp | 1.0 | overflow best 0.2915 last 0.2915 rows 28 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 36.3 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 1.8 | repair_Remaining best 326626 last 326626 rows 118 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1419/1419 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 1.5 | last meaningful line 0.3 h ago (421/421 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 65.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-494614-1-probe | ot-rb-494614-1-probe | probe | 0.0 | last meaningful line 0.0 h ago (5916/5916 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 6.2 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 1.2 | last meaningful line 0.1 h ago (15359/15359 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 1.0 | last meaningful line 0.2 h ago (21198/21198 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1167497-4815 | 1167497 | lb_1995_1995 | 0.5 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1334152-27114 | 1334152 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1420507-12500 | 1420507 | drv | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1441049-20010 | 1441049 | drv | 0.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1598062-16424 | 1598062 | drv | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1640932-21727 | 1640932 | stage1 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1657038-1324 | 1657038 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | macros_only_0 | 2.0 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | seamrev_f688f6ebbd | seamrev_f688f6ebbd | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 0.6 | last meaningful line 0.3 h ago (1111/1111 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 0.6 | last meaningful line 0.3 h ago (1133/1133 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 1.0 | last meaningful line 0.7 h ago (1113/1113 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 1.0 | last meaningful line 0.7 h ago (1133/1133 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_EN_0__1-2320218 | kv3_bb_hg_EN_0__1 | 3_3_place_gp | 0.8 | overflow best 0.6473 last 0.6473 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-2340328 | kv3_bb_hg_ES_3__2 | 3_3_place_gp | 0.8 | overflow best 0.6064 last 0.6088 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_4__3-2367894 | kv3_bb_hg_ES_4__3 | 3_3_place_gp | 0.7 | overflow best 0.7228 last 0.7257 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2390623 | kv3_bb_hg_WN_0__1 | 3_3_place_gp | 0.7 | overflow best 0.7261 last 0.7299 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2412807 | kv3_bb_hg_WS_3__2 | 3_3_place_gp | 0.7 | overflow best 0.7472 last 0.7472 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_4__3-2433051 | kv3_bb_hg_WS_4__3 | 3_3_place_gp | 0.7 | overflow best 0.7237 last 0.7237 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-2453149 | kv3_bb_hgi_EN_0__1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-2231504 | kv3_bb_hgi_WN_0__1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-2484723 | kv3_bb_pc_EN_0__1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-2491270 | kv3_bb_pc_ES_4__3 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-2514839 | kv3_bb_pc_WN_0__1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-2560374 | kv3_bb_pc_WS_4__3 | 3_4_place_resized | 0.6 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-2743943 | kv3_bb_pv_S_3e__pv_S_2e | 3_3_place_gp | 0.6 | overflow best 0.4881 last 0.4881 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2752940 | kv3_bb_pv_S_4e__pv_S_3e | 3_3_place_gp | 0.5 | overflow best 0.7043 last 0.7043 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 3.9 | overflow best 0.3109 last 0.3109 rows 33 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_3_floorplan_tapcell | 0.8 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.8 | repair_Violations best 504493 last 504493 rows 22 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-3212898-14077 | 3212898 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 2.4 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-3841271-9186 | 3841271 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 4.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | s81dk_serdes__t15__cla3d02796_abs | s81dk_serdes__t15 | dry5 | 0.0 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | s81dk_slice_station__t24__cl64811a5d_abs | s81dk_slice_station__t24 | dry5 | 0.1 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_18c25ce7a9 | seamrev_18c25ce7a9 | check | 0.6 | last meaningful line 0.6 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2119414_ff_70875 | so_2119414_ff_70875 | sta | 0.9 | last meaningful line 0.2 h ago (1679/1679 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_2119414_tt_70875 | so_2119414_tt_70875 | sta | 0.9 | last meaningful line 0.2 h ago (1688/1688 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_2931774_ff_64355 | so_2931774_ff_64355 | sta | 0.5 | last meaningful line 0.0 h ago (1791/1791 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_2931774_tt_64355 | so_2931774_tt_64355 | sta | 0.5 | last meaningful line 0.1 h ago (1798/1798 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_3199208_pg_28922 | so_3199208_pg_28922 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t0_6 | tiles_runs_sample_rt_tiles_t0_6 | drt | 0.1 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t2_1 | tiles_runs_sample_rt_tiles_t2_1 | drt | 0.1 | last meaningful line 0.0 h ago (818/818 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t5_18 | tiles_runs_sample_rt_tiles_t5_18 | drt | 0.1 | last meaningful line 0.0 h ago (450/450 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-251080 | coll_core | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_pv_v1n-3218088 | kv3_pv_v1n | 5_1_grt | 0.9 | last meaningful line 0.3 h ago (421/421 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 5_1_grt | 8.6 | last meaningful line 0.1 h ago (1187/1187 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | hat_gate_after_TT | 8.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 6.6 | last meaningful line 0.0 h ago (4503/4503 lines) | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-295877 | slw_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 50.5 |  | NO-DATA: no log found |  |
| epyc8 | kvdk_kv3_hg_v1p6_bm | kvdk_kv3_hg_v1p6_bm | kv3_hg_v1p5 | 0.2 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-0-check | ot-rb-2772532-0-check | check | 1.3 | last meaningful line 0.1 h ago (15372/15372 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-2949148-2-check_digest | ot-rb-2949148-2-check_digest | check_digest | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-330425-4575 | 330425 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-4159620-10826 | 4159620 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-487324-1376 | 487324 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | s81dk_ot_s81sl_leaf__t3_abs | s81dk_ot_s81sl_leaf__t3_abs | ot_s81sl_leaf__t67 | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | s81dk_serdes__t15__cla2127225_bm | s81dk_serdes__t15 | ot_s81sl_leaf__t67 | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | s81dk_serdes__t1__clb45db5be_bm | s81dk_serdes__t1 | ot_s81sl_leaf__t67 | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3286524_tt_91441 | so_3286524_tt_91441 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.2 | overflow best 0.656 last 0.9261 rows 38 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (776/778 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (6825/6825 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1092/1092 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.7539 last 0.7539 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.5 | overflow best 0.6421 last 0.6652 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 3.3 | last meaningful line 0.6 h ago (427/427 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 3.3 | last meaningful line 0.9 h ago (427/427 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v1__r889141819_abs | kvdk_kv3_hg_v1__r889141819_abs | kv3_hg_v1__r88f4bfb40 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v1__r88f4bfb40_abs | kvdk_kv3_hg_v1__r88f4bfb40_abs | kv3_hg_v1__r88f4bfb40 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v1p3__r8c662a835_bm | kvdk_kv3_hg_v1p3__r8c662a835_bm | kv3_hg_v1__r88f4bfb40 | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v3_bm | kvdk_kv3_hg_v3_bm | kv3_hg_v1__r88f4bfb40 | 0.3 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ot-rb-644652-0-check | ot-rb-644652-0-check | check | 1.7 | last meaningful line 0.1 h ago (15378/15378 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | deck_pin | 1.3 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2079910-22780 | 2079910 | check | 0.7 | last meaningful line 0.1 h ago (15378/15378 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | qp-valeg3 | qp-valeg3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | qp-vav3 | qp-vav3 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | romantic_sutherland | romantic_sutherland | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_086561e138 | seamrev_086561e138 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_2623201_ff_2048 | so_2623201_ff_2048 | sta | 0.2 | last meaningful line -0.0 h ago (1569/1569 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2623201_tt_2048 | so_2623201_tt_2048 | sta | 0.2 | last meaningful line 0.1 h ago (1103/1103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_nkpad_c622 | so_nkpad_c622 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_runs_kit4n_v2e_tiles_sample_plan | tiles_runs_kit4n_v2e_tiles_sample_plan | plan | 0.7 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 1.5 h ago (146/146 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 3.9 | last meaningful line 0.2 h ago (348/349 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (7883/7883 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 2.3 | last meaningful line 0.5 h ago (402805/402805 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 0.6 | last meaningful line 0.1 h ago (2528/2528 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-103383-23101 | 103383 | check | 0.3 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | merged_3 | 3.1 | last meaningful line -0.0 h ago (1307/1307 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2511395-17276 | 2511395 | check | 0.8 | last meaningful line 0.8 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-272367-17154 | 272367 | check | 0.2 | last meaningful line 0.2 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-584845-30779 | 584845 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-627776-13224 | 627776 | check | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 3.5 | last meaningful line 0.2 h ago (463/463 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | s81dk_ot_s81sl_leaf__t72_bm | s81dk_ot_s81sl_leaf__t72_bm | slice_station__t49 | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | s81dk_slice_station__t25_abs | s81dk_slice_station__t25_abs | slice_station__t49 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | s81dk_slice_station__t38_abs | s81dk_slice_station__t38_abs | slice_station__t49 | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | s81dk_slice_station__t49_bm | s81dk_slice_station__t49_bm | slice_station__t49 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1152936_ff_81937 | so_1152936_ff_81937 | sta | 1.3 | last meaningful line 0.3 h ago (802/802 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_1152936_tt_81937 | so_1152936_tt_81937 | sta | 1.3 | last meaningful line 0.3 h ago (805/805 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_2008556_short_cc1075f5bd | so_2008556_short_cc1075f5bd | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_3652650_ff_27999 | so_3652650_ff_27999 | sta | 0.5 | last meaningful line 0.2 h ago (944/944 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3652650_tt_27999 | so_3652650_tt_27999 | sta | 0.5 | last meaningful line 0.2 h ago (942/942 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | so_4083733_pg_50056 | so_4083733_pg_50056 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_706735_ff_50948 | so_706735_ff_50948 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_706735_tt_50948 | so_706735_tt_50948 | sta | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_748677_ff_81028 | so_748677_ff_81028 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_748677_tt_81028 | so_748677_tt_81028 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_786919_ff_14131 | so_786919_ff_14131 | sta | 0.0 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_786919_tt_14131 | so_786919_tt_14131 | sta | 0.0 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_792669_ff_46129 | so_792669_ff_46129 | sta | 0.0 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_792669_tt_46129 | so_792669_tt_46129 | sta | 0.0 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t1_12 | tiles_runs_sample_rt_tiles_t1_12 | drt | 0.1 | last meaningful line 0.0 h ago (682/682 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t3_22 | tiles_runs_sample_rt_tiles_t3_22 | drt | 0.0 | last meaningful line 0.0 h ago (606/606 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 11.1 | last meaningful line 0.2 h ago (407/408 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | rtl_lint | 2.6 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.9 | last meaningful line 0.7 h ago (414/416 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | selrange | 3.1 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_2_yosys | 1.9 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_3_place_gp | 1.3 | overflow best 0.159 last 0.159 rows 38 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (7499/7499 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_3_place_gp | 1.3 | overflow best 0.1944 last 0.1944 rows 37 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (419/435 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 65.7 |  | NO-DATA: no log found |  |
| intel3 | loving_hopper | loving_hopper | merged_1.m12 | 0.1 |  | NO-DATA: empty log |  |
| intel3 | musing_murdock | musing_murdock | merged_1.m12 | 0.1 |  | NO-DATA: empty log |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 2.6 | last meaningful line 0.2 h ago (21206/21206 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 2.3 | last meaningful line 0.1 h ago (21201/21201 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 1.2 | last meaningful line 0.1 h ago (9151/9151 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-1828788-30629 | 1828788 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1873873-7616 | 1873873 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (185/185 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_0 | 2.6 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_0 | 2.4 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2414272-8128 | 2414272 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-2448918-29376 | 2448918 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2584811-14250 | 2584811 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-287074-20889 | 287074 | run | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 2.0 |  | NO-DATA: no log found |  |
| intel3 | otc-387383-5427 | 387383 | check | 1.3 | last meaningful line 1.0 h ago (184/184 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 3.6 | last meaningful line 3.5 h ago (6/6 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 1.4 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-2635611-ins | s2eco-sle_su_l1 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | probe_arr_tt | probe_arr_tt | probe | 0.6 | last meaningful line 0.1 h ago (3047/3047 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_20a9aaf968 | seamrev_20a9aaf968 | check | 0.8 | last meaningful line 0.7 h ago (174/174 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | seamrev_43473330df | seamrev_43473330df | regrid2 | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | seamrev_95194ddabc | seamrev_95194ddabc | regrid2 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_f07356532e | seamrev_f07356532e | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 0.6 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 0.6 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_2297534_ff_70606 | so_2297534_ff_70606 | sta | 0.2 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_2297534_tt_70606 | so_2297534_tt_70606 | sta | 0.2 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_587232_short_ccbe27ba27 | so_587232_short_ccbe27ba27 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_772981_short_2aceb8575a | so_772981_short_2aceb8575a | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | s81dk_col_h9_r0_p6__t1__pv6398a5b7_bm | s81dk_col_h9_r0_p6__t1 | col_h9_r0_p6__t1__pvb38a9d6c | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r0_p6__t1__pvb38a9d6c_bm | s81dk_col_h9_r0_p6__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_serdes__t12_bm | s81dk_serdes__t12_bm | col_h9_r0_p6__t1__pvb38a9d6c | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_serdes__t16_bm | s81dk_serdes__t16_bm | col_h9_r0_p6__t1__pvb38a9d6c | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_serdes__t1__clfe1f0815_bm | s81dk_serdes__t1 | col_h9_r0_p6__t1__pvb38a9d6c | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_serdes__t3_abs | s81dk_serdes__t3_abs | col_h9_r0_p6__t1__pvb38a9d6c | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_serdes__t4_bm | s81dk_serdes__t4_bm | col_h9_r0_p6__t1__pvb38a9d6c | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-676672-10520 | 676672 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-74210-10906 | 74210 | route | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r1__t1__cl49d7a23e__pv461b5256_bm | s81dk_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r1__t1__cl49d7a23e__pvc22584f3_abs | s81dk_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_348972_ff_52747 | so_348972_ff_52747 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_348972_tt_52747 | so_348972_tt_52747 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-1001101 | s2eco-dp_col_h9_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-9964-18371 | 9964 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 6.3 | last meaningful line 0.6 h ago (835629/835629 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 8.4 | last meaningful line 1.4 h ago (1846/2027 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 8.2 | last meaningful line 0.6 h ago (683/683 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 8.2 | last meaningful line 0.4 h ago (474/474 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 8.8 | last meaningful line 0.2 h ago (467/467 lines) | PROGRESS: log still growing |  |

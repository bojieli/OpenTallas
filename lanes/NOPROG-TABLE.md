# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 194, 'NO-DATA': 42, 'KEEP': 9, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 18.6 | drt_violations best 1123 last 1123 rows 15 | before-window best 65802, window best 1123 | R5 iteration 10 report: 1606 o | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.9 | overflow best 0.2121 last 0.4152 rows 205 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5e-3109748 | kv3_pv_v5e | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-3424281 | kv3_pv_v7 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 1.9 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 3.9 | last meaningful line 0.5 h ago (1227/1227 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.0 | overflow best 0.2962 last 0.4544 rows 255 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (1402/1870 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (365/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.3 h ago (769/769 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (888/888 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | kvdk_kv3_hg_v1p4_abs | kvdk_kv3_hg_v1p4_abs | kv3_hg_v1p4 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-3633266-0-check | ot-rb-3633266-0-check | check | 0.5 | last meaningful line 0.0 h ago (16623/16623 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 3.9 | last meaningful line 0.2 h ago (667/667 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-258419-857 | 258419 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3485654-2775 | 3485654 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3950926-3882 | 3950926 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-4057940-5506 | 4057940 | lb_1995_1995 | 0.3 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 26.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 26.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 1_synth | 2.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.8966 last 0.8966 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_pc_ES_3__2-2454750 | kv3_bb_pc_ES_3__2 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (253/267 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_pc_WS_3__2-2655307 | kv3_bb_pc_WS_3__2 | 5_1_grt | 0.2 | last meaningful line -0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-2446548 | kv3_pv_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_3_place_gp | 3.0 | overflow best 0.2971 last 0.2971 rows 141 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-2654122 | phy_bridge__eng | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 3.9 | last meaningful line 0.6 h ago (772/772 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 7.8 | last meaningful line 2.3 h ago (85/85 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | friendly_hopper | friendly_hopper | witness_parent | 0.1 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p2_abs | kvdk_kv3_hg_v1p2_abs | kv3_hg_v1p3__r838481cd7 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p3__r838481cd7_abs | kvdk_kv3_hg_v1p3__r838481cd7_abs | kv3_hg_v1p3__r838481cd7 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 66.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-0-check | ot-rb-2182879-0-check | check | 0.5 | last meaningful line 0.3 h ago (20868/20868 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 2.0 | last meaningful line 0.1 h ago (15375/15375 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | ot-rb-967603-1-check_digest | ot-rb-967603-1-check_digest | check_digest | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1041170-17958 | 1041170 | merged_0 | 1.2 | last meaningful line 0.0 h ago (2123/2123 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1089503-5186 | 1089503 | geom_eol | 1.2 | last meaningful line 0.8 h ago (2007/2007 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1455559-16659 | 1455559 | geom_eol | 0.9 | last meaningful line 0.5 h ago (2315/2315 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2171889-3228 | 2171889 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2484114-21930 | 2484114 | check | 0.3 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 0.2 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2657784-19950 | 2657784 | route | 0.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2810293-27673 | 2810293 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2864422-5421 | 2864422 | ndr1 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2959765-29974 | 2959765 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 5.1 | last meaningful line 0.4 h ago (669/669 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 2.8 | last meaningful line 0.2 h ago (660/660 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | s81c911-plant | s81c911-plant | plant | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 1.1 | last meaningful line 0.2 h ago (431224/431224 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | s81dk_bk_sel__t2_abs | s81dk_bk_sel__t2_abs | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | s81dk_ot_s81sl_leaf__t1_bm | s81dk_ot_s81sl_leaf__t1_bm | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | s81dk_ot_s81sl_leaf__t45_bm | s81dk_ot_s81sl_leaf__t45_bm | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1731270_ff_35181 | so_1731270_ff_35181 | sta | 0.7 | last meaningful line 0.1 h ago (59630/59630 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_1731270_tt_35181 | so_1731270_tt_35181 | sta | 0.8 | last meaningful line 0.1 h ago (59649/59649 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_1899406_ff_67465 | so_1899406_ff_67465 | sta | 0.6 | last meaningful line 0.0 h ago (59835/59835 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1899406_tt_67465 | so_1899406_tt_67465 | sta | 0.6 | last meaningful line 0.0 h ago (59858/59858 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2550140_short_cbc1bc130d | so_2550140_short_cbc1bc130d | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_260198_ff_3051 | so_260198_ff_3051 | sta | 1.7 | last meaningful line 0.8 h ago (105538/105538 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_260198_tt_3051 | so_260198_tt_3051 | sta | 1.7 | last meaningful line 0.8 h ago (107296/107296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | busy_beaver | busy_beaver | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 2.7 | overflow best 0.6708 last 0.6817 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.8127 last 0.8177 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | selrange | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 7.8 | last meaningful line 2.0 h ago (60/60 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1523/1539 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 2.0 | last meaningful line 0.8 h ago (421/421 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 65.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 6.7 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 1.7 | last meaningful line 0.1 h ago (15365/15365 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 1.5 | last meaningful line 0.1 h ago (21206/21206 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1420507-12500 | 1420507 | drv | 0.8 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1441049-20010 | 1441049 | drv | 0.7 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1598062-16424 | 1598062 | drv | 0.6 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1956602-24676 | 1956602 | drv | 0.2 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2019022-8508 | 2019022 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2032625-9542 | 2032625 | drv | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 2.5 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | s81dk_ot_s81sl_leaf__t22_abs | s81dk_ot_s81sl_leaf__t22_abs | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | s81dk_ot_s81sl_leaf__t44__clf4ea6d4b_abs | s81dk_ot_s81sl_leaf__t44 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 1.1 | last meaningful line 0.8 h ago (1111/1111 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 1.1 | last meaningful line 0.8 h ago (1133/1133 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_1790319_ff_82424 | so_1790319_ff_82424 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1790319_tt_82424 | so_1790319_tt_82424 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 1.5 | last meaningful line 0.0 h ago (2170/2170 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 1.5 | last meaningful line 0.0 h ago (2188/2188 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 8.9 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (1499/1499 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (198/212 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (199/213 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (198/213 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2752940 | kv3_bb_pv_S_4e__pv_S_3e | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 4.4 | overflow best 0.3109 last 0.4178 rows 77 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.8389 last 0.8432 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.2 h ago (527/527 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.3 | repair_Violations best 378813 last 378813 rows 31 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | kvdk_kv3_hg_abs | kvdk_kv3_hg_abs | kv3_hg | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvdk_kv3_hg_v1p3__r81da466fe_abs | kvdk_kv3_hg_v1p3__r81da466fe_abs | kv3_hg | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 0.4 | last meaningful line 0.0 h ago (2527/2527 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-256075-8997 | 256075 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3212898-14077 | 3212898 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 2.9 | last meaningful line 0.1 h ago (439/439 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-602896-1891 | 602896 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-687159-3036 | 687159 | 3_5_place_dp | 0.0 | repair_Violations best 378813 last 378813 rows 31 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 4.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_f5f245a876 | seamrev_f5f245a876 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2119414_short_1bdf50fc52 | so_2119414_short_1bdf50fc52 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2931774_short_dd1ff9c161 | so_2931774_short_dd1ff9c161 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3199208_short_2500b281e0 | so_3199208_short_2500b281e0 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t10_25 | tiles_runs_sample_rt_tiles_t10_25 | drt | 0.1 | last meaningful line 0.0 h ago (874/874 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t12_28 | tiles_runs_sample_rt_tiles_t12_28 | drt | 0.1 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t14_22 | tiles_runs_sample_rt_tiles_t14_22 | drt | 0.1 | last meaningful line 0.0 h ago (790/790 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t14_9 | tiles_runs_sample_rt_tiles_t14_9 | drt | 0.1 | last meaningful line 0.0 h ago (839/839 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-251080 | coll_core | 3_3_place_gp | 0.6 | overflow best 0.3993 last 0.4018 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | selrange | 1.9 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_pv_v1n-3218088 | kv3_pv_v1n | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (423/423 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | hat_gate_after_TT | 9.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | postcts_gate_TT | 9.4 | last meaningful line 0.0 h ago (901/901 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (360/377 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-295877 | slw_hc2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6090/6090 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 51.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1296473-0-check | ot-rb-1296473-0-check | check | 0.1 | last meaningful line 0.0 h ago (16497/16497 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-2-check_digest | ot-rb-2772532-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1471496-9212 | 1471496 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1487269-28221 | 1487269 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1496698-30894 | 1496698 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1501530-9001 | 1501530 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-330425-4575 | 330425 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-sle_su_l1__cl5ea486db-1035812 | s2eco-sle_su_l1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_3286524_pg_91441 | so_3286524_pg_91441 | pg_check | 0.5 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.2 | last meaningful line 0.3 h ago (228/228 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_4_place_resized | 2.7 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 2.4 | last meaningful line 1.0 h ago (776/778 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 5_1_grt | 4.9 | last meaningful line 0.3 h ago (368/1377 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | hat_gate_before_TT | 2.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3371653 | slw_su_c | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (8178/8178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.8 | overflow best 0.6577 last 0.6577 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.0 | overflow best 0.372 last 0.372 rows 32 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 3.8 | last meaningful line 0.4 h ago (429/429 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 3.8 | last meaningful line 0.4 h ago (429/429 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v1__r889141819_bm | kvdk_kv3_hg_v1__r889141819_bm | kv3_hub_C | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hg_v1__r88f4bfb40_bm | kvdk_kv3_hg_v1__r88f4bfb40_bm | kv3_hub_C | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | ot-rb-644652-2-check_digest | ot-rb-644652-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | shorts | 1.8 |  | NO-DATA: empty log |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 0.4 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3322515-10107 | 3322515 | via_access.run | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | qp-ecog2t | qp-ecog2t | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | qp-ecog2v | qp-ecog2v | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3215723_ff_76472 | so_3215723_ff_76472 | sta | 0.2 | last meaningful line 0.0 h ago (973/973 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3215723_tt_76472 | so_3215723_tt_76472 | sta | 0.2 | last meaningful line 0.0 h ago (1039/1039 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 2.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 4.4 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.5 | last meaningful line 0.5 h ago (53/53 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 2.8 | last meaningful line 1.0 h ago (402805/402805 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 1.1 | last meaningful line 0.2 h ago (2530/2530 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-103383-23101 | 103383 | check | 0.8 | last meaningful line 0.5 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | shorts | 3.6 |  | NO-DATA: empty log |  |
| intel2 | otc-2051715-25817 | 2051715 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2511395-17276 | 2511395 | check | 1.3 | last meaningful line 1.3 h ago (123/123 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-627776-13224 | 627776 | check | 0.6 | last meaningful line 0.5 h ago (124/124 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 4.0 | last meaningful line 0.4 h ago (465/465 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | so_1152936_short_0c6f6a704f | so_1152936_short_0c6f6a704f | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_3652650_ff_27999 | so_3652650_ff_27999 | sta | 1.0 | last meaningful line 0.1 h ago (2347/2347 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_3652650_tt_27999 | so_3652650_tt_27999 | sta | 1.0 | last meaningful line 0.1 h ago (2394/2394 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | so_3732711_short_c0899d3fe2 | so_3732711_short_c0899d3fe2 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_4083733_short_78f16043ab | so_4083733_short_78f16043ab | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_706735_ff_50948 | so_706735_ff_50948 | sta | 0.6 | last meaningful line 0.0 h ago (1377/1377 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_706735_tt_50948 | so_706735_tt_50948 | sta | 0.6 | last meaningful line 0.3 h ago (729/729 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_748677_ff_81028 | so_748677_ff_81028 | sta | 0.5 | last meaningful line 0.2 h ago (1295/1295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_748677_tt_81028 | so_748677_tt_81028 | sta | 0.5 | last meaningful line 0.2 h ago (1318/1318 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t11_6 | tiles_runs_sample_rt_tiles_t11_6 | drt | 0.2 | last meaningful line 0.0 h ago (428/428 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t12_7 | tiles_runs_sample_rt_tiles_t12_7 | drt | 0.2 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t1_12 | tiles_runs_sample_rt_tiles_t1_12 | drt | 0.6 | last meaningful line 0.0 h ago (877/877 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t3_22 | tiles_runs_sample_rt_tiles_t3_22 | drt | 0.5 | last meaningful line 0.0 h ago (686/686 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 11.6 | drt_violations best 432355 last 432355 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.1 | last meaningful line 1.0 h ago (410/414 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.4 | last meaningful line 1.2 h ago (414/418 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.8978 last 0.8978 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.1 h ago (99/99 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (5776/5776 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_4_place_resized | 1.8 | last meaningful line 0.2 h ago (460/460 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.1 | last meaningful line 0.5 h ago (436/442 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 66.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 3.1 | last meaningful line 0.2 h ago (21208/21208 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 2.8 | last meaningful line 0.1 h ago (21205/21205 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 1.7 | last meaningful line 0.2 h ago (9155/9155 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 0.9 | last meaningful line 0.8 h ago (185/185 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_0 | 3.1 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_0 | 2.9 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | macros_only.clip | 0.6 |  | NO-DATA: empty log |  |
| intel3 | otc-2584811-14250 | 2584811 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-2785624-8484 | 2785624 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3113894-19874 | 3113894 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 2.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 1.9 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | probe_arr_tt | probe_arr_tt | probe | 1.1 | last meaningful line 0.0 h ago (38766/38766 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | seamrev_20a9aaf968 | seamrev_20a9aaf968 | check | 1.3 | last meaningful line 1.2 h ago (174/174 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | seamrev_7282c268da | seamrev_7282c268da | check | 0.3 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | seamrev_95194ddabc | seamrev_95194ddabc | regrid2 | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | seamrev_bb09e4ef31 | seamrev_bb09e4ef31 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 1.1 | last meaningful line 0.2 h ago (875/875 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 1.1 | last meaningful line 0.2 h ago (875/875 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_2297534_short_9fb7eae971 | so_2297534_short_9fb7eae971 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3488086_ff_11653 | so_3488086_ff_11653 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3488086_tt_11653 | so_3488086_tt_11653 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_587232_short_ccbe27ba27 | so_587232_short_ccbe27ba27 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_h1core20_tt | so_h1core20_tt | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | so_h1core20b_tt | so_h1core20b_tt | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | tiles_runs_sample_rt_tiles_t12_19 | tiles_runs_sample_rt_tiles_t12_19 | drt | 0.2 | last meaningful line 0.0 h ago (681/681 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | tiles_runs_sample_rt_tiles_t13_2 | tiles_runs_sample_rt_tiles_t13_2 | drt | 0.2 | last meaningful line 0.0 h ago (927/927 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-676672-10520 | 676672 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-74210-10906 | 74210 | route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r0_p1__t1__pv697f40c9_abs | s81dk_col_h9_r0_p1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r1__t1__cl49d7a23e__pv4108910d_bm | s81dk_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r1__t1__cl49d7a23e__pv49f0ba38_bm | s81dk_col_h9_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | skewA_tt | skewA_tt | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 7.1 | last meaningful line 0.2 h ago (835631/835631 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 8.7 | last meaningful line 0.3 h ago (731/731 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 8.7 | last meaningful line 0.4 h ago (476/476 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 9.3 | last meaningful line 0.4 h ago (469/469 lines) | PROGRESS: log still growing |  |

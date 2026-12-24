# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 13:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 188, 'NO-DATA': 36, 'KEEP': 7, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 18.8 | drt_violations best 1122 last 1122 rows 16 | before-window best 65802, window best 1122 | R5 iteration 15 report: 1116 o | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 4.1 | overflow best 0.2121 last 0.2297 rows 259 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.8853 last 0.8853 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | port_bind | 2.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.916 last 0.916 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.5 h ago (136/136 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.776 last 0.776 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 2.5 | last meaningful line 0.1 h ago (423/423 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5e-3109748 | kv3_pv_v5e | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (268/268 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-3424281 | kv3_pv_v7 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 2.2 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 4.1 | last meaningful line 0.8 h ago (1227/1227 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.2 | overflow best 0.2962 last 0.5334 rows 292 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (1899/1899 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (368/369 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.8 | last meaningful line 0.5 h ago (769/769 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.9948 last 0.9948 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | kvdk_kv3_hg_v1p4_bm | kvdk_kv3_hg_v1p4_bm | kv3_hg_v1p4 | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-3633266-0-check | ot-rb-3633266-0-check | check | 0.7 | last meaningful line 0.2 h ago (16625/16625 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 4.1 | last meaningful line 0.4 h ago (667/667 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-3950926-3882 | 3950926 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-554217-939 | 554217 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-631083-23401 | 631083 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-632265-24776 | 632265 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-632936-31543 | 632936 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-638290-15659 | 638290 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-639906-26034 | 639906 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 26.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 26.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 2.6 | last meaningful line -0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.7028 last 0.7028 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 1.0 | repair_Viol best 2845 last 2845 rows 1141 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_pc_ES_3__2-2454750 | kv3_bb_pc_ES_3__2 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (306/331 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-2446548 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_3_place_gp | 3.2 | overflow best 0.1992 last 0.1992 rows 175 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 4.1 | overflow best 0.8609 last 0.8609 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 8.1 | last meaningful line 2.5 h ago (85/85 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p2_abs | kvdk_kv3_hg_v1p2_abs | kv3_hg_v1p3__r838481cd7 | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p3__r838481cd7_abs | kvdk_kv3_hg_v1p3__r838481cd7_abs | kv3_hg_v1p3__r838481cd7 | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 66.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-0-check | ot-rb-2182879-0-check | check | 0.7 | last meaningful line 0.0 h ago (20996/20996 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 2.2 | last meaningful line 0.2 h ago (15377/15377 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1455559-16659 | 1455559 | geom_eol | 1.2 | last meaningful line 0.8 h ago (2315/2315 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 0.4 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2657784-19950 | 2657784 | route | 0.4 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3103946-29916 | 3103946 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3133721-4127 | 3133721 | lb_997_997 | 0.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3176140-26036 | 3176140 | dump_bbef.json | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3178621-17912 | 3178621 | ndr1 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3231842-29536 | 3231842 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3233137-14104 | 3233137 | dump | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3261001-18545 | 3261001 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3319602-12029 | 3319602 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 5.4 | last meaningful line 0.2 h ago (671/671 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 3.0 | last meaningful line 0.2 h ago (662/662 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 1.4 | last meaningful line 0.0 h ago (432410/432410 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | s81c911-wrP | s81c911-wrP | checkP | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | s81dk_bk_sel__t2_bm | s81dk_bk_sel__t2_bm | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | s81dk_ot_s81sl_leaf__t6_abs | s81dk_ot_s81sl_leaf__t6_abs | ot_s81sl_leaf__t45 | 0.2 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | s81dk_serdes__t2_abs | s81dk_serdes__t2_abs | ot_s81sl_leaf__t45 | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81dk_slice_station__t24__cl66b71008_abs | s81dk_slice_station__t24 | ot_s81sl_leaf__t45 | 0.2 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1731270_short_779aec274d | so_1731270_short_779aec274d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1899406_short_068d339bfd | so_1899406_short_068d339bfd | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2550140_short_cbc1bc130d | so_2550140_short_cbc1bc130d | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.8825 last 0.8825 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.0 | overflow best 0.397 last 0.397 rows 52 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.6601 last 0.6601 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | selrange | 0.8 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_5_place_dp | 1.8 | repair_Violations best 823112 last 823112 rows 3 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.6 | repair_Violations best 3.18369e+06 last 3.18369e+06 rows 12 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (1540/1542 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 2.3 | last meaningful line 1.0 h ago (421/421 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 65.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 7.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 1.9 | last meaningful line 0.2 h ago (15367/15367 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 1.8 | last meaningful line 0.1 h ago (21210/21210 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1420507-12500 | 1420507 | drv | 1.0 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1441049-20010 | 1441049 | drv | 1.0 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1598062-16424 | 1598062 | drv | 0.8 | last meaningful line 0.1 h ago (321/321 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1956602-24676 | 1956602 | drv | 0.4 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2019022-8508 | 2019022 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2032625-9542 | 2032625 | drv | 0.3 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2123350-29984 | 2123350 | drv6 | 0.2 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | macros_only_7 | 2.7 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 1.3 | last meaningful line 1.0 h ago (1111/1111 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 1.3 | last meaningful line 1.0 h ago (1133/1133 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_1790319_ff_82424 | so_1790319_ff_82424 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1790319_tt_82424 | so_1790319_tt_82424 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 1.8 | last meaningful line 0.2 h ago (3933/3933 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 1.8 | last meaningful line 0.2 h ago (5055/5055 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 9.1 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (264/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (262/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 4.7 | overflow best 0.3109 last 0.313 rows 114 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.681 last 0.681 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8007 last 0.8007 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.6 | repair_Violations best 339231 last 339231 rows 35 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | kvdk_kv3_hg_bm | kvdk_kv3_hg_bm | dry8 | 0.2 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvdk_kv3_hg_v1p3__r81da466fe_bm | kvdk_kv3_hg_v1p3__r81da466fe_bm | dry8 | 0.2 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvdk_kv3_phy_bm | kvdk_kv3_phy_bm | dry8 | 0.0 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 0.7 | last meaningful line 0.2 h ago (2535/2535 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-256075-8997 | 256075 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3212898-14077 | 3212898 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 3.2 | last meaningful line 0.1 h ago (509/509 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 5.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_f5f245a876 | seamrev_f5f245a876 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2119414_short_1bdf50fc52 | so_2119414_short_1bdf50fc52 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2931774_short_dd1ff9c161 | so_2931774_short_dd1ff9c161 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_runs_sample_rt_tiles_t14_9 | tiles_runs_sample_rt_tiles_t14_9 | drt | 0.4 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | wizardly_shtern | wizardly_shtern | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5497/5497 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-251080 | coll_core | 3_3_place_gp | 0.9 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.6922 last 0.6922 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1972936 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3218088 | kv3_pv_v1n | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | postcts_gate_TT | 9.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-1746528 | slw_fe_v1 | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | stage_odb_guard | 9.6 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (1642/1642 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-295877 | slw_hc2 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6197/6197 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 51.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1296473-0-check | ot-rb-1296473-0-check | check | 0.4 | last meaningful line 0.0 h ago (16623/16623 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-3-check_gaps | ot-rb-2772532-3-check_gaps | check_gaps | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1501530-9001 | 1501530 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1531514-18358 | 1531514 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1951494-22929 | 1951494 | lb_997_997 | 0.0 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1973975-24721 | 1973975 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1986521-25541 | 1986521 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-sle_su_l1__cl5ea486db-1035812 | s2eco-sle_su_l1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_3286524_short_ca305faf1d | so_3286524_short_ca305faf1d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.4 | overflow best 0.6165 last 0.8322 rows 52 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 3.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (776/780 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 5_1_grt | 5.2 | last meaningful line 0.5 h ago (368/1383 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3789568 | hd_lep0N | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-3655909 | sle_su_c | 2_3_floorplan_tapcell | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3371653 | slw_su_c | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8525/8525 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 2.1 | overflow best 0.6347 last 0.6347 rows 19 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 2.2 | repair_Remaining best 263220 last 263220 rows 118 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 4.1 | last meaningful line 0.6 h ago (429/429 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 4.1 | last meaningful line 0.1 h ago (431/431 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | ot-rb-644652-3-check_gaps | ot-rb-644652-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | deck_pin | 2.1 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 0.7 | last meaningful line 0.1 h ago (500/500 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3322515-10107 | 3322515 | via_access.run | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | qp-fgeco | qp-fgeco | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | qp-fgg2 | qp-fgg2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3215723_short_76765eae96 | so_3215723_short_76765eae96 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_kit4n_v2e_seam_pair_tiles_merge | tiles_kit4n_v2e_seam_pair_tiles_merge | merge | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | synth_odb_v | 2.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 4.6 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.8 h ago (53/53 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.4 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 3.0 | last meaningful line 1.3 h ago (402805/402805 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 1.4 | last meaningful line 0.4 h ago (2530/2530 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-103383-23101 | 103383 | check | 1.0 | last meaningful line 0.8 h ago (123/123 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 3.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2051715-25817 | 2051715 | lb_1995_1995 | 0.3 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2511395-17276 | 2511395 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-627776-13224 | 627776 | check | 0.8 | last meaningful line 0.8 h ago (124/124 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-756221-27219 | 756221 | lb_1995_1995 | 0.8 | last meaningful line 0.6 h ago (227/227 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 4.3 | last meaningful line 0.2 h ago (467/467 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | so_2347332_short_8dfea93f82 | so_2347332_short_8dfea93f82 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2352356_short_a71fc358dc | so_2352356_short_a71fc358dc | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2363211_short_c303603e63 | so_2363211_short_c303603e63 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3652650_ff_27999 | so_3652650_ff_27999 | sta | 1.2 | last meaningful line 0.3 h ago (2347/2347 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_3652650_tt_27999 | so_3652650_tt_27999 | sta | 1.2 | last meaningful line -0.0 h ago (7744/7744 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_3732711_short_c0899d3fe2 | so_3732711_short_c0899d3fe2 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_4083733_short_78f16043ab | so_4083733_short_78f16043ab | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_706735_ff_50948 | so_706735_ff_50948 | sta | 0.8 | last meaningful line 0.0 h ago (1654/1654 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_706735_tt_50948 | so_706735_tt_50948 | sta | 0.8 | last meaningful line 0.1 h ago (1662/1662 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_748677_ff_81028 | so_748677_ff_81028 | sta | 0.8 | last meaningful line 0.1 h ago (2265/2265 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_748677_tt_81028 | so_748677_tt_81028 | sta | 0.8 | last meaningful line 0.1 h ago (2287/2287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t12_7 | tiles_runs_sample_rt_tiles_t12_7 | drt | 0.4 | last meaningful line 0.0 h ago (723/723 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 11.9 | drt_violations best 432355 last 432355 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.4 | last meaningful line 1.3 h ago (410/414 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.6 | last meaningful line 1.5 h ago (414/418 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | selrange | 0.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3910493 | dsdv_slice_c1x_C__t9 | selrange | 0.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 3.9 | overflow best 0.786 last 0.8063 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.8133 last 0.8349 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (6254/6254 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (262/262 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.3 | last meaningful line 0.8 h ago (436/1443 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 66.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 3.3 | last meaningful line 0.2 h ago (21210/21210 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 3.1 | last meaningful line 0.1 h ago (21207/21207 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 1.9 | last meaningful line 0.2 h ago (9157/9157 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 1.1 | last meaningful line 1.0 h ago (185/185 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | deck_pin | 3.3 | last meaningful line 3.2 h ago (1/1 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | deck_pin | 3.2 | last meaningful line 3.0 h ago (1/1 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | macros_only_0 | 0.9 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2584811-14250 | 2584811 | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2785624-8484 | 2785624 | lb_1995_1995 | 0.7 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3113894-19874 | 3113894 | run | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 2.7 |  | NO-DATA: no log found |  |
| intel3 | otc-3941165-16782 | 3941165 | check | 0.0 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 2.2 | last meaningful line 0.2 h ago (395/395 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | seamrev_20a9aaf968 | seamrev_20a9aaf968 | check | 1.6 | last meaningful line 1.5 h ago (174/174 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | seamrev_7282c268da | seamrev_7282c268da | check | 0.6 | last meaningful line 0.5 h ago (117/117 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_95194ddabc | seamrev_95194ddabc | regrid2 | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | seamrev_bb09e4ef31 | seamrev_bb09e4ef31 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 1.3 | last meaningful line 0.0 h ago (1908/1908 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 1.3 | last meaningful line 0.0 h ago (2155/2155 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_3488086_ff_11653 | so_3488086_ff_11653 | sta | 0.3 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3488086_tt_11653 | so_3488086_tt_11653 | sta | 0.3 | last meaningful line 0.0 h ago (670/670 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3770745_ff_46904 | so_3770745_ff_46904 | sta | 0.1 | last meaningful line 0.0 h ago (32129/32129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3770745_tt_46904 | so_3770745_tt_46904 | sta | 0.1 | last meaningful line 0.0 h ago (32128/32128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_h1core20b_tt | so_h1core20b_tt | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | tiles_runs_sample_rt_tiles_t12_19 | tiles_runs_sample_rt_tiles_t12_19 | drt | 0.5 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | tiles_runs_sample_rt_tiles_t13_2 | tiles_runs_sample_rt_tiles_t13_2 | drt | 0.5 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-676672-10520 | 676672 | route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-74210-10906 | 74210 | route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2162363_ff_97918 | so_2162363_ff_97918 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2162363_tt_97918 | so_2162363_tt_97918 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r2__t1__clb8d86cd5__pv8d57997d_bm | s81dk_col_h9_r2__t1 | col_h10_r2__t1__cl99efd374__pv9ae398c2 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-kv3_bb_pc_WS_3__2-2655307 | kv3_bb_pc_WS_3__2 | 5_1_grt | 0.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 7.3 | last meaningful line 0.4 h ago (835631/835631 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_2_tapbal_grt | 4.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 5_1_grt | 2.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 8.9 | last meaningful line 0.5 h ago (731/731 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 9.0 | last meaningful line 0.6 h ago (476/476 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 9.6 | last meaningful line 0.2 h ago (471/471 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 3, 'NO-DATA': 44, 'YOUNG': 141, 'KEEP': 8, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 16.3 | drt_violations best 1616 last 1616 rows 11 | before-window best 225904, window best 1616 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-kv3_pv_v1n-922698 | kv3_pv_v1n | 5_1_grt | 8.9 | grt rounds 15 overflow 9:4299 -> 10:3624 -> 11:3492 -> 12:3267 -> 13:3044 -> 14:2964 | GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.1 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | selrange | 1.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-153216 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.1 h ago (1030/1030 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | hat_gate_after_TT | 1.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8102 last 0.8102 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 1.6 | last meaningful line 0.1 h ago (657/657 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 1.6 | last meaningful line 0.2 h ago (426/426 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 1.6 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | merged_0 | 1.4 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-287292-1470 | 287292 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 1.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-288968-16935 | 288968 | sdc_lint | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-9639-24143 | 9639 | check | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 24.4 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 24.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3697620_short_8f7584274f | so_3697620_short_8f7584274f | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-3676915 | kv3_pv_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-377033 | kv3_pv_v3 | 3_3_place_gp | 2.2 | overflow best 0.304 last 0.3835 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.4 | last meaningful line 0.0 h ago (908/908 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 5.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | keen_maxwell | keen_maxwell | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 63.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 4.6 | last meaningful line 0.4 h ago (835625/835625 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | ot-rb-696520-3-check_gaps | ot-rb-696520-3-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2795135-4758 | 2795135 | geom_eol | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3112304-17026 | 3112304 | route | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3138013-13109 | 3138013 | route | 0.2 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3293260-419 | 3293260 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 2.6 | last meaningful line 0.5 h ago (657/657 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 2.6 | last meaningful line 0.2 h ago (554/554 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-slw_su_l1__cla2a78701-3977919 | s2eco-slw_su_l1 | route | 2.6 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | seamrev_b197ee0e98 | seamrev_b197ee0e98 | check | 0.2 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | seamrev_ecc0f6b77d | seamrev_ecc0f6b77d | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_1651644_short_bedb9975fe | so_1651644_short_bedb9975fe | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2525205_ff_88525 | so_2525205_ff_88525 | sta | 0.7 | last meaningful line 0.1 h ago (42736/42736 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2525205_tt_88525 | so_2525205_tt_88525 | sta | 0.7 | last meaningful line 0.1 h ago (42748/42748 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 0.6 | last meaningful line 0.3 h ago (937/937 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 0.6 | last meaningful line 0.3 h ago (944/944 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | vibrant_bartik | vibrant_bartik | merged_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 8.2 | overflow best 0.227 last 0.4095 rows 483 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 19.9 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.1 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 5.6 | repair_Remaining best 128355 last 128355 rows 246 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-glue-930262 | glue | tt_setup_repair_grt | 8.9 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 34.5 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-4191164 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 4.9 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 4.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 63.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 4.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3954181-2281 | 3954181 | lb_1995_1995 | 0.3 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3986862-2487 | 3986862 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | otc-4187306-19625 | 4187306 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_0b12151488 | seamrev_0b12151488 | check | 0.6 | last meaningful line 0.5 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_177ee64417 | seamrev_177ee64417 | check | 0.5 | last meaningful line 0.3 h ago (184/184 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | seamrev_cad1886377 | seamrev_cad1886377 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1774849_pg_55820 | so_1774849_pg_55820 | abstract_exact | 1.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | so_3826944_short_9f3656dbcc | so_3826944_short_9f3656dbcc | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_4129042_pg_30534 | so_4129042_pg_30534 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_4178578_ff_85682 | so_4178578_ff_85682 | sta | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_4178578_tt_85682 | so_4178578_tt_85682 | sta | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 6.6 | last meaningful line 5.0 h ago (780/1801 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.1 h ago (539/539 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_4_place_resized | 2.3 | last meaningful line 0.2 h ago (356/356 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_3_place_gp | 2.3 | overflow best 0.0987 last 0.0987 rows 227 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9452 last 0.9536 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-187611 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-156816-8702 | 156816 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-210307-7374 | 210307 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 0.7 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-361816-5051 | 361816 | job | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_0add3b0f77 | seamrev_0add3b0f77 | check | 0.1 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_4c0033776e | seamrev_4c0033776e | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_7213a13d14 | seamrev_7213a13d14 | check | 0.1 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_7867691dab | seamrev_7867691dab | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_81b5312f22 | seamrev_81b5312f22 | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3884923_ff_23211 | so_3884923_ff_23211 | sta | 0.3 | last meaningful line 0.0 h ago (38764/38764 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3884923_tt_23211 | so_3884923_tt_23211 | sta | 0.3 | last meaningful line 0.1 h ago (1555/1555 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | affectionate_archimedes | affectionate_archimedes | parent_only_2.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-coll_core-1336462 | coll_core | 3_3_place_gp | 0.6 | overflow best 0.2877 last 0.2877 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-1289287 | kv3_pv_v1n | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (17546/17546 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 5_1_grt | 6.8 | last meaningful line 0.0 h ago (1226/1226 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (2729/2764 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 4.9 | repair_TNS best 1.45156e+06 last 1.45156e+06 rows 58 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6278/6279 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | hat_gate_after_TT | 10.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (2595/2609 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 48.8 |  | NO-DATA: no log found |  |
| epyc8 | nice_kowalevski | nice_kowalevski | parent_only_2.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-1754866-22178 | 1754866 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1951084-23262 | 1951084 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3842765_tt_13395 | so_3842765_tt_13395 | sta | 4.5 | last meaningful line -0.0 h ago (122332/122332 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5556/5556 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (6371/6371 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7312/7312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 1.6 | last meaningful line 0.2 h ago (423/423 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 1.6 | last meaningful line 0.4 h ago (423/423 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-554295-18553 | 554295 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-554340-30193 | 554340 | check | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-554815-2681 | 554815 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_266635_short_b46255cf0c | so_266635_short_b46255cf0c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-glue-1854155 | glue | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (6213/6213 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 2.1 | last meaningful line 0.3 h ago (331/331 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.3 | last meaningful line -0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 2.4 | last meaningful line 0.2 h ago (9163/9163 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | ot-rb-1503381-0-check | ot-rb-1503381-0-check | check | 0.9 | last meaningful line 0.0 h ago (3089/3089 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 0.5 | last meaningful line 0.0 h ago (402644/402644 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-3099472-0-check | ot-rb-3099472-0-check | check | 0.3 | last meaningful line 0.0 h ago (118603/118603 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | macros_only_3 | 1.3 |  | NO-DATA: empty log |  |
| intel2 | otc-2824081-15484 | 2824081 | lb_997_997 | 0.4 | last meaningful line 0.3 h ago (100/100 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-3891580-13119 | 3891580 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 1.4 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | run | 4.0 |  | NO-DATA: empty log |  |
| intel2 | otc-708992-22182 | 708992 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 1.8 | last meaningful line 0.2 h ago (451/451 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | slw_ref_l1_4035476 | slw_ref_l1_4035476 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | slw_ref_l2_4035478 | slw_ref_l2_4035478 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | slw_ref_l3_4035479 | slw_ref_l3_4035479 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_2220453_short_608c6162dd | so_2220453_short_608c6162dd | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2447119_short_302c490acc | so_2447119_short_302c490acc | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2732843_short_85583f4ccb | so_2732843_short_85583f4ccb | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 9.4 | last meaningful line 1.0 h ago (399/400 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_5_place_dp | 2.1 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-3474605 | kv3_pv_v12 | 3_3_place_gp | 2.4 | overflow best 0.3047 last 0.3047 rows 69 | YOUNG: stage 1.0 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_3_place_gp | 2.9 | overflow best 0.0993 last 0.0993 rows 172 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-3358114 | kv3_pv_v3n | 3_3_place_gp | 2.5 | overflow best 0.3118 last 0.4896 rows 73 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 63.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 1.4 | last meaningful line 0.2 h ago (432574/432574 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 1.3 | last meaningful line 0.1 h ago (11792/11792 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 0.8 | last meaningful line 0.3 h ago (21073/21073 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 0.6 | last meaningful line 0.3 h ago (21072/21072 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1068212-14281 | 1068212 | route | 1.4 | last meaningful line 0.0 h ago (1197/1197 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-1172249-457 | 1172249 | lb_1995_1995 | 1.3 | last meaningful line 1.3 h ago (118/118 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| intel3 | otc-2386038-25376 | 2386038 | merged.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-293462-14283 | 293462 | - | 1.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | merged_3 | 2.8 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3138335-22681 | 3138335 | lb_997_997 | 0.2 | last meaningful line 0.2 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 2.0 | last meaningful line 1.8 h ago (199/199 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 1.9 | last meaningful line 1.8 h ago (6/6 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | seamrev_245559e9a1 | seamrev_245559e9a1 | check | 0.8 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | seamrev_6ee42fb99a | seamrev_6ee42fb99a | check | 0.7 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 0.7 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1619822_short_802ae928d7 | so_1619822_short_802ae928d7 | scan | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1694392_short_5e648d2f11 | so_1694392_short_5e648d2f11 | scan | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | so_1866188_short_e30c314475 | so_1866188_short_e30c314475 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_1876969_short_7853e16df2 | so_1876969_short_7853e16df2 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_2084794_short_70a2bc6f2d | so_2084794_short_70a2bc6f2d | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_2227718_short_0c6ee24bef | so_2227718_short_0c6ee24bef | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3468582_ff_94110 | so_3468582_ff_94110 | sta | 0.1 | last meaningful line 0.0 h ago (638/638 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3468582_tt_94110 | so_3468582_tt_94110 | sta | 0.1 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3487896_ff_13593 | so_3487896_ff_13593 | sta | 0.1 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3487896_tt_13593 | so_3487896_tt_13593 | sta | 0.1 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3541020_ff_55125 | so_3541020_ff_55125 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3541020_tt_55125 | so_3541020_tt_55125 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3613348_ff_82251 | so_3613348_ff_82251 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3613348_tt_82251 | so_3613348_tt_82251 | sta | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv87853a7e-1702763 | s2eco-dp_col_h9_r0_p6__t1 | route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_521400_ff_96415 | so_521400_ff_96415 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_521400_tt_96415 | so_521400_tt_96415 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-1578100-30432 | 1578100 | run | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v3-899124 | kv3_pv_v3 | 3_3_place_gp | 6.9 | overflow best 0.2978 last 0.7261 rows 996 | before-window best 0.432, window best 0.2978 | PROGRESS: overflow improved 31.1 % in window |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 6.4 | last meaningful line 0.4 h ago (679/679 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 6.5 | last meaningful line 0.4 h ago (428/428 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 7.1 | last meaningful line 0.1 h ago (459/459 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 9.0 | last meaningful line 0.1 h ago (480/480 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 11.1 | last meaningful line 4.3 h ago (1547/1548 lines) | PROGRESS: log still growing |  |

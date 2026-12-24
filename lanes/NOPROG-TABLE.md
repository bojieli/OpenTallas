# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 11:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 162, 'NO-DATA': 37, 'KEEP': 7, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 16.8 | drt_violations best 1418 last 1418 rows 13 | before-window best 225904, window best 1418 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.7783 last 0.81 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.5 h ago (1030/1030 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-960939 | ot_s81sl_leaf__t15 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.4397 last 0.4397 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9078 last 0.9122 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | postcts_gate_TT | 1.9 | last meaningful line 0.0 h ago (920/920 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-876612 | slw_sc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4746 last 4746 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.5641 last 0.5641 rows 37 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | ot-rb-1216349-0-check | ot-rb-1216349-0-check | check | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1179302-12721 | 1179302 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1190247-16404 | 1190247 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 2.1 | last meaningful line 0.2 h ago (659/659 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 2.1 | last meaningful line 0.0 h ago (473/473 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 2.1 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | parent_only_0 | 1.9 | last meaningful line 0.0 h ago (1334/1334 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-287292-1470 | 287292 | sdc_lint | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 1.6 | last meaningful line 0.2 h ago (402/402 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-288968-16935 | 288968 | sdc_lint | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 24.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 24.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.1 | last meaningful line -0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.1 | last meaningful line 0.5 h ago (85/85 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 64.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 5.3 | last meaningful line 1.1 h ago (835625/835625 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 0.2 | last meaningful line 0.2 h ago (15101/15101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-136918-21664 | 136918 | landing | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-180550-32502 | 180550 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-220319-3930 | 220319 | w1 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3138013-13109 | 3138013 | route | 1.0 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3293260-419 | 3293260 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3378291-12900 | 3378291 | geom_eol | 0.7 | last meaningful line 0.5 h ago (2777/2777 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3678920-27712 | 3678920 | geom_eol | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3680154-1584 | 3680154 | geom_eol | 0.5 | last meaningful line 0.3 h ago (313/313 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3680493-28759 | 3680493 | geom_eol | 0.5 | last meaningful line 0.3 h ago (159/159 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3877755-1853 | 3877755 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 3.4 | last meaningful line 0.2 h ago (661/661 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 3.3 | last meaningful line 0.2 h ago (609/609 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-4176407-30092 | 4176407 | geom_eol | 0.2 | last meaningful line 0.1 h ago (621/621 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-53121-9668 | 53121 | run | 0.2 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 1.0 | last meaningful line 0.5 h ago (348/348 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | so_199068_ff_83157 | so_199068_ff_83157 | sta | 0.0 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_199068_tt_83157 | so_199068_tt_83157 | sta | 0.0 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 1.4 | last meaningful line 0.2 h ago (107552/107552 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 1.4 | last meaningful line 0.2 h ago (107566/107566 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.8 h ago (134/134 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 8.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 20.4 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.6 | overflow best 0.2958 last 0.2958 rows 67 | YOUNG: stage 1.0 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 6.1 | last meaningful line 0.3 h ago (60/60 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 35.0 | last meaningful line 1.2 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 0.6 | overflow best 0.6354 last 0.6354 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (1393/1393 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | epic_mayer | epic_mayer | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 0.3 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 5.4 |  | NO-DATA: no log found |  |
| epyc14 | hgiw_cl42fixfz_D | hgiw_cl42fixfz_D | - | 5.4 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 63.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-452141-2-check_gaps | ot-rb-452141-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 5.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-273927-5072 | 273927 | check | 0.3 | last meaningful line 0.2 h ago (124/124 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-407401-29617 | 407401 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc14 | seamrev_26e7a3cc03 | seamrev_26e7a3cc03 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_d2230a3726 | seamrev_d2230a3726 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_4178578_short_53357fa67e | so_4178578_short_53357fa67e | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.7 | last meaningful line 0.6 h ago (539/539 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5e-111578 | kv3_pv_v5e | 3_5_place_dp | 2.8 | last meaningful line 0.2 h ago (162/162 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7-245057 | kv3_pv_v7 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 0.6 | overflow best 0.6224 last 0.6224 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-1233085-24213 | 1233085 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-156816-8702 | 156816 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-210307-7374 | 210307 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 1.2 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_08fd538599 | seamrev_08fd538599 | check | 0.1 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_0add3b0f77 | seamrev_0add3b0f77 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_1dbfa7c48b | seamrev_1dbfa7c48b | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_7213a13d14 | seamrev_7213a13d14 | regrid2 | 0.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_8a0dd89be3 | seamrev_8a0dd89be3 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_ca3f0a1be3 | seamrev_ca3f0a1be3 | check | 0.1 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_501503_short_a8dd95b08e | so_501503_short_a8dd95b08e | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-1336462 | coll_core | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | 1_2_yosys | 1.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-1289287 | kv3_pv_v1n | 4_1_cts | 1.1 | last meaningful line 0.3 h ago (17623/17623 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (1341/1396 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 7.6 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 5.4 | repair_TNS best 676675 last 676675 rows 1104 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6370/6370 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | postcts_gate_FF | 10.5 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | 5_1_grt | 6.3 | last meaningful line 0.1 h ago (2655/2699 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 49.3 |  | NO-DATA: no log found |  |
| epyc8 | gallant_rosalind | gallant_rosalind | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | jovial_shannon | jovial_shannon | short | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-2309478-0-check | ot-rb-2309478-0-check | check | 0.4 | last meaningful line 0.0 h ago (6165/6165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-0-check | ot-rb-2772532-0-check | check | 0.1 | last meaningful line 0.0 h ago (15223/15223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1951084-23262 | 1951084 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-2178136-16208 | 2178136 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (17623/17623 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2308738-30311 | 2308738 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-1244202 | s2eco-dp_kv3_hgi_v8 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | so_2475627_ff_89008 | so_2475627_ff_89008 | sta | 0.3 | last meaningful line 0.0 h ago (1591/1591 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2475627_tt_89008 | so_2475627_tt_89008 | sta | 0.3 | last meaningful line 0.0 h ago (2308/2308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2603344_ff_6960 | so_2603344_ff_6960 | env_provenance_check | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2603344_tt_6960 | so_2603344_tt_6960 | env_provenance_check | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2620498_ff_11966 | so_2620498_ff_11966 | sta | 0.2 | last meaningful line 0.1 h ago (961/961 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2620498_tt_11966 | so_2620498_tt_11966 | sta | 0.2 | last meaningful line 0.1 h ago (980/980 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3842765_pg_13395 | so_3842765_pg_13395 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | stoic_golick | stoic_golick | macros_only_1.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | vigilant_babbage | vigilant_babbage | macros_only_1.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | tt_setup_repair | 3.2 | repair_Violations best 14986 last 15009 rows 62 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (6447/6447 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1058852 | slw_st_a_v2 | 3_3_place_gp | 0.2 | overflow best 0.2461 last 0.2461 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.2 | repair_Viol best 4035 last 4035 rows 243 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 2.1 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 2.1 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | ot-rb-644652-0-check | ot-rb-644652-0-check | check | 0.5 | last meaningful line 0.0 h ago (15362/15362 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1349429-3656 | 1349429 | lb_1995_1995 | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | pipe_736595_25752 | pipe_736595_25752 | merge | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1004314_ff_31465 | so_1004314_ff_31465 | sta | 0.3 | last meaningful line 0.0 h ago (63627/63627 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_1004314_tt_31465 | so_1004314_tt_31465 | sta | 0.3 | last meaningful line 0.0 h ago (63693/63693 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_1326986_ff_63794 | so_1326986_ff_63794 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1326986_tt_63794 | so_1326986_tt_63794 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1341981_ff_61912 | so_1341981_ff_61912 | sta | 0.0 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1341981_tt_61912 | so_1341981_tt_61912 | sta | 0.0 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_736538_short_8bd2121bfd | so_736538_short_8bd2121bfd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_822297_ff_63619 | so_822297_ff_63619 | sta | 0.4 | last meaningful line 0.0 h ago (68163/68163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.3 h ago (146/146 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 2.6 | last meaningful line 0.2 h ago (336/337 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.8 | overflow best 0.7515 last 0.7515 rows 28 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 2.9 | last meaningful line 0.2 h ago (9167/9167 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 1.0 | last meaningful line 0.3 h ago (402647/402647 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-3099472-0-check | ot-rb-3099472-0-check | check | 0.8 | last meaningful line 0.0 h ago (118748/118748 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | macros_only_2 | 1.8 | last meaningful line -0.0 h ago (389/389 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-2824081-15484 | 2824081 | lb_997_997 | 0.9 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-3729239-11193 | 3729239 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 1.9 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | check | 4.5 | last meaningful line 4.0 h ago (240/240 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-708992-22182 | 708992 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 2.3 | last meaningful line 0.2 h ago (453/453 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | so_1152936_ff_81937 | so_1152936_ff_81937 | sta | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_1152936_tt_81937 | so_1152936_tt_81937 | sta | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2447119_short_302c490acc | so_2447119_short_302c490acc | scan | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_692371_short_85583f4ccb | so_692371_short_85583f4ccb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_769523_short_468d77ec16 | so_769523_short_468d77ec16 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 9.9 | last meaningful line 0.3 h ago (403/404 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | selrange | 1.9 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9939 last 0.9939 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (298/298 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 64.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 1.9 | last meaningful line 0.2 h ago (432576/432576 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | ot-rb-1148280-0-check | ot-rb-1148280-0-check | check | 1.8 | last meaningful line 0.1 h ago (11802/11802 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 1.3 | last meaningful line 0.1 h ago (21194/21194 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 1.1 | last meaningful line 0.1 h ago (21195/21195 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_1 | 1.3 |  | NO-DATA: empty log |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only.clip | 1.2 |  | NO-DATA: empty log |  |
| intel3 | otc-257921-20380 | 257921 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-287074-20889 | 287074 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-293462-14283 | 293462 | - | 2.3 |  | NO-DATA: no log found |  |
| intel3 | otc-2961127-19793 | 2961127 | deck_pin | 3.3 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-3138335-22681 | 3138335 | lb_997_997 | 0.7 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | otc-387383-5427 | 387383 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-392785-6430 | 392785 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-396922-13374 | 396922 | run | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 2.5 | last meaningful line 2.3 h ago (199/199 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 2.4 | last meaningful line 2.3 h ago (6/6 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 0.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_6ee42fb99a | seamrev_6ee42fb99a | check | 1.2 | last meaningful line 1.0 h ago (127/127 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 1.2 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | so_3541020_pg_55125 | so_3541020_pg_55125 | pg_check | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3673821_pg_20790 | so_3673821_pg_20790 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3842966_ff_48153 | so_3842966_ff_48153 | sta | 0.4 | last meaningful line 0.0 h ago (59659/59659 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_3842966_tt_48153 | so_3842966_tt_48153 | sta | 0.4 | last meaningful line 0.0 h ago (59680/59680 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-74210-10906 | 74210 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-1001101 | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-9964-18371 | 9964 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (1846/1912 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 6.9 | last meaningful line 0.4 h ago (681/681 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 7.0 | last meaningful line 0.4 h ago (430/430 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 7.6 | last meaningful line 0.6 h ago (459/459 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 9.5 | last meaningful line 0.1 h ago (482/482 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 11.6 | last meaningful line 4.8 h ago (1547/1548 lines) | PROGRESS: log still growing |  |

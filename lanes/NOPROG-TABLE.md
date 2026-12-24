# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'NO-DATA': 35, 'YOUNG': 178, 'KEEP': 8, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 17.1 | drt_violations best 1418 last 1418 rows 13 | before-window best 225904, window best 1418 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:13237 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc10 | busy_northcutt | busy_northcutt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_1_place_gp_skip_io | 2.4 | overflow best 0.4333 last 0.4333 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.8 h ago (1030/1030 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-960939 | ot_s81sl_leaf__t15 | 3_3_place_gp | 0.5 | overflow best 0.3072 last 0.3072 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | tt_setup_repair | 1.0 | repair_TNS best 322.133 last 322.133 rows 305 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | postcts_gate_TT | 2.2 | last meaningful line 0.1 h ago (1910/1910 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-876612 | slw_sc_v1 | 3_3_place_gp | 0.5 | overflow best 0.3094 last 0.3117 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.1 | repair_Viol best 4746 last 4746 rows 436 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | laneR_flat | laneR_flat | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (641/641 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | laneR_hier | laneR_hier | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (886/886 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-1776438-0-check | ot-rb-1776438-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1179302-12721 | 1179302 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1190247-16404 | 1190247 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1401880-16028 | 1401880 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 2.4 | last meaningful line 0.4 h ago (659/659 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 2.4 | last meaningful line 0.2 h ago (475/475 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 2.4 | last meaningful line 0.2 h ago (476/476 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | otc-2512974-11896 | 2512974 | shorts | 2.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-287292-1470 | 287292 | sdc_lint | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 1.8 | last meaningful line 0.1 h ago (565/565 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-288968-16935 | 288968 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 25.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 25.1 |  | NO-DATA: no log found |  |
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
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1544933 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 8.9 | repair_Violations best 6017 last 6017 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.5 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 20.7 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4134793 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 5.8 | overflow best 0.2506 last 0.2666 rows 115 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 6.3 | last meaningful line 0.5 h ago (60/60 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 35.3 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 0.8 | overflow best 0.5618 last 0.5618 rows 31 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1398/1398 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 0.5 | last meaningful line 0.2 h ago (259/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 5.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 64.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-494614-0-check | ot-rb-494614-0-check | check | 0.2 | last meaningful line 0.0 h ago (6038/6038 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 5.2 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 0.2 | last meaningful line 0.0 h ago (15223/15223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-660996-0-check | ot-rb-660996-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-407401-29617 | 407401 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 1.0 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-520471-32325 | 520471 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-576409-17347 | 576409 | lb_1995_1995 | 0.1 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-587572-23446 | 587572 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | practical_chatterjee | practical_chatterjee | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | seamrev_04e0576d3f | seamrev_04e0576d3f | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_26e7a3cc03 | seamrev_26e7a3cc03 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | seamrev_2c31b8dcb8 | seamrev_2c31b8dcb8 | check | 0.1 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_1_place_gp_skip_io | 2.9 | overflow best 0.4736 last 0.5193 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_4_place_resized | 0.8 | repair_Remaining best 310879 last 310879 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-156816-8702 | 156816 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1817359-4224 | 1817359 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-210307-7374 | 210307 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 1.4 | last meaningful line 0.3 h ago (289/289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 3.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_1dbfa7c48b | seamrev_1dbfa7c48b | check | 0.3 | last meaningful line 0.3 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_72c9d653d1 | seamrev_72c9d653d1 | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | seamrev_8a0dd89be3 | seamrev_8a0dd89be3 | check | 0.3 | last meaningful line 0.3 h ago (120/120 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_b0aacf92d1 | seamrev_b0aacf92d1 | check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_ca3f0a1be3 | seamrev_ca3f0a1be3 | check | 0.4 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_cad15200cb | seamrev_cad15200cb | check | 0.2 | last meaningful line 0.2 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_501503_short_a8dd95b08e | so_501503_short_a8dd95b08e | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1n-1289287 | kv3_pv_v1n | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (17717/17717 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | tt_setup_repair_grt | 7.6 | repair_Viol best 146 last 146 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (336/338 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 5.6 | repair_TNS best 463056 last 463056 rows 1601 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6374/6374 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | postcts_gate_TT | 10.8 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | tt_setup_repair_grt | 6.6 | repair_Viol best 2 last 2 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 49.5 |  | NO-DATA: no log found |  |
| epyc8 | gallant_rosalind | gallant_rosalind | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (17717/17717 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | ot-rb-2309478-0-check | ot-rb-2309478-0-check | check | 0.6 | last meaningful line 0.0 h ago (6173/6173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-0-check | ot-rb-2772532-0-check | check | 0.3 | last meaningful line 0.0 h ago (15350/15350 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-2949148-0-check | ot-rb-2949148-0-check | check | 0.2 | last meaningful line 0.0 h ago (6037/6037 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2178136-16208 | 2178136 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (17717/17717 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3177161-17864 | 3177161 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3180633-7977 | 3180633 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | reverent_ardinghelli | reverent_ardinghelli | macros_only_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_2475627_short_0114babfbd | so_2475627_short_0114babfbd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2603344_ff_6960 | so_2603344_ff_6960 | env_provenance_check | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2603344_tt_6960 | so_2603344_tt_6960 | env_provenance_check | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2620498_ff_11966 | so_2620498_ff_11966 | sta | 0.4 | last meaningful line 0.0 h ago (2507/2507 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2620498_tt_11966 | so_2620498_tt_11966 | sta | 0.4 | last meaningful line 0.0 h ago (2572/2572 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_3842765_short_e27a4a4b96 | so_3842765_short_e27a4a4b96 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | sweet_dirac | sweet_dirac | macros_only_3.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 1_2_yosys | 1.7 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.758 last 0.758 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (613/613 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | tt_setup_repair | 3.4 | repair_Violations best 14986 last 15004 rows 108 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (6451/6451 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.3 | repair_Viol best 4027 last 4027 rows 390 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 2.3 | last meaningful line 0.4 h ago (425/425 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 2.3 | last meaningful line 0.4 h ago (425/425 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | ot-rb-1652561-0-check | ot-rb-1652561-0-check | check | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-1660857-0-check | ot-rb-1660857-0-check | check | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-644652-0-check | ot-rb-644652-0-check | check | 0.7 | last meaningful line 0.2 h ago (15364/15364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | macros_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | otc-1349429-3656 | 1349429 | check | 0.3 | last meaningful line 0.2 h ago (15364/15364 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | qp-vf3 | qp-vf3 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1004314_short_76765eae96 | so_1004314_short_76765eae96 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1326986_pg_63794 | so_1326986_pg_63794 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1341981_short_b46255cf0c | so_1341981_short_b46255cf0c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_822297_short_f3f45e00ec | so_822297_short_f3f45e00ec | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 2.9 | last meaningful line 0.2 h ago (338/339 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 3.0 | overflow best 0.6338 last 0.6338 rows 34 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | ot-rb-1181784-0-check | ot-rb-1181784-0-check | check | 3.1 | last meaningful line 0.0 h ago (9238/9238 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 1.3 | last meaningful line 0.5 h ago (402648/402648 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | ot-rb-3099472-0-check | ot-rb-3099472-0-check | check | 1.1 | last meaningful line 0.2 h ago (118756/118756 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | merged_1 | 2.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-2824081-15484 | 2824081 | lb_997_997 | 1.2 | last meaningful line 1.0 h ago (100/100 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 2.2 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | run | 4.8 |  | NO-DATA: empty log |  |
| intel2 | otc-708992-22182 | 708992 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 2.5 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | so_1152936_ff_81937 | so_1152936_ff_81937 | sta | 0.3 | last meaningful line 0.1 h ago (384/384 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_1152936_tt_81937 | so_1152936_tt_81937 | sta | 0.3 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2008556_ff_78796 | so_2008556_ff_78796 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2008556_tt_78796 | so_2008556_tt_78796 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2016133_ff_85440 | so_2016133_ff_85440 | sta | 0.0 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2016133_tt_85440 | so_2016133_tt_85440 | sta | 0.0 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | so_692371_short_85583f4ccb | so_692371_short_85583f4ccb | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 10.1 | last meaningful line 0.5 h ago (403/404 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | selrange | 2.1 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-1966966 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.8 h ago (130/130 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6395 last 0.6395 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7075 last 0.7075 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (298/298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 64.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 2.1 | last meaningful line 0.4 h ago (432576/432576 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 1.6 | last meaningful line 0.1 h ago (21202/21202 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 1.3 | last meaningful line 0.3 h ago (21195/21195 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 0.2 | last meaningful line 0.0 h ago (9022/9022 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-815729-0-check | ot-rb-815729-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-820225-0-check | ot-rb-820225-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_0 | 1.6 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_1 | 1.4 |  | NO-DATA: empty log |  |
| intel3 | otc-257921-20380 | 257921 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-287074-20889 | 287074 | check | 0.3 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2961127-19793 | 2961127 | shorts | 3.5 |  | NO-DATA: empty log |  |
| intel3 | otc-3138335-22681 | 3138335 | lb_997_997 | 1.0 | last meaningful line 0.8 h ago (118/118 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 1.0 |  | NO-DATA: no log found |  |
| intel3 | otc-387383-5427 | 387383 | check | 0.3 | last meaningful line 0.2 h ago (184/184 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-396922-13374 | 396922 | run | 0.3 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 2.8 | last meaningful line 2.5 h ago (199/199 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 2.6 | last meaningful line 2.5 h ago (6/6 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 0.4 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | seamrev_43473330df | seamrev_43473330df | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 1.5 | last meaningful line 1.3 h ago (132/132 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | seamrev_f07356532e | seamrev_f07356532e | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_3541020_short_96906eca8b | so_3541020_short_96906eca8b | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3673821_short_f0a5a3d8c5 | so_3673821_short_f0a5a3d8c5 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_3842966_short_71b0c50a66 | so_3842966_short_71b0c50a66 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_587232_ff_83732 | so_587232_ff_83732 | sta | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_587232_tt_83732 | so_587232_tt_83732 | sta | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_614883_ff_24902 | so_614883_ff_24902 | sta | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_614883_tt_24902 | so_614883_tt_24902 | sta | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | so_772981_ff_2391 | so_772981_ff_2391 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_772981_tt_2391 | so_772981_tt_2391 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-74210-10906 | 74210 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p6__t1__pv0012ba28-1772494 | s2eco-dp_col_h9_r0_p6__t1 | route | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-1001101 | s2eco-dp_col_h9_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664-ins | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-9964-18371 | 9964 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 7.4 | last meaningful line 0.4 h ago (1846/1950 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 7.2 | last meaningful line 0.6 h ago (681/681 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 7.2 | last meaningful line 0.2 h ago (470/470 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 7.8 | last meaningful line 0.2 h ago (461/461 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 9.8 | last meaningful line 0.4 h ago (482/482 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t7-3449887 | svc_lo_dsdv_svc_rs__t7 | 5_2_route | 11.9 | last meaningful line 5.0 h ago (1547/1548 lines) | PROGRESS: log still growing |  |

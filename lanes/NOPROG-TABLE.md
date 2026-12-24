# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 11:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 180, 'NO-DATA': 34, 'KEEP': 16, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 17.3 | drt_violations best 1364 last 1364 rows 14 | before-window best 225904, window best 1364 | R5 iteration 10 report: 1606  | DRT-BOX-STALL: iteration 10 report: 1606 of 1616 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 2.6 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (136/136 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | gen_lint_check | 1.0 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-872135 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.8 | last meaningful line 0.5 h ago (136/136 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | gen_lint_check | 1.0 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.1 h ago (1032/1032 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.7 | overflow best 0.5519 last 0.5555 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | pregrt_ff_hold | 1.2 | repair_TNS best 566265 last 566265 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | postcts_gate_TT | 2.4 | last meaningful line -0.0 h ago (67455/67455 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-876612 | slw_sc_v1 | 3_3_place_gp | 0.8 | overflow best 0.0993 last 0.0993 rows 53 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 2_1_floorplan | 1.3 | last meaningful line 0.0 h ago (924/924 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-1579110 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.9 | last meaningful line 0.2 h ago (670/670 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (635/635 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | port_bind | 0.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dreamy_herschel | dreamy_herschel | macros_only_1.m3 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | elastic_lewin | elastic_lewin | macros_only_1.m3 | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1179302-12721 | 1179302 | lb_1995_1995 | 0.6 | last meaningful line 0.5 h ago (118/118 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1190247-16404 | 1190247 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1401880-16028 | 1401880 | run | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 2.6 | last meaningful line 0.2 h ago (661/661 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2031730-14144 | 2031730 | route | 2.6 | last meaningful line 0.1 h ago (479/479 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2062108-18624 | 2062108 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2067264-32197 | 2067264 | route | 2.6 | last meaningful line 0.1 h ago (482/482 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-2889501-15300 | 2889501 | route | 2.1 | last meaningful line 0.3 h ago (565/565 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 25.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 25.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | rtl_lint | 1.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_2_place_iop | 1.7 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 2.6 | last meaningful line 0.1 h ago (769/769 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.6 | last meaningful line 1.0 h ago (85/85 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 64.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 5.8 | last meaningful line 0.2 h ago (835629/835629 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-0-check | ot-rb-4156837-0-check | check | 0.7 | last meaningful line 0.0 h ago (15351/15351 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | ot-rb-604657-0-check | ot-rb-604657-0-check | check | 0.3 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ot-rb-967603-0-check | ot-rb-967603-0-check | check | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-220319-3930 | 220319 | macros_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 3.9 | last meaningful line 0.4 h ago (663/663 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-4137070-26273 | 4137070 | route | 3.8 | last meaningful line 0.1 h ago (619/619 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-4176407-30092 | 4176407 | geom_eol | 0.7 | last meaningful line 0.5 h ago (621/621 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-455156-18306 | 455156 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-781656-27241 | 781656 | landing | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 1.5 | last meaningful line 0.1 h ago (646/646 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | seamrev_bbf8e12470 | seamrev_bbf8e12470 | check | 0.1 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_199068_short_877bcdea64 | so_199068_short_877bcdea64 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2550140_ff_32132 | so_2550140_ff_32132 | sta | 1.9 | last meaningful line 0.5 h ago (107552/107552 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_2550140_tt_32132 | so_2550140_tt_32132 | sta | 1.9 | last meaningful line 0.5 h ago (107566/107566 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_260198_ff_3051 | so_260198_ff_3051 | sta | 0.5 | last meaningful line 0.0 h ago (878/878 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_260198_tt_3051 | so_260198_tt_3051 | sta | 0.5 | last meaningful line 0.1 h ago (879/879 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_539250_ff_53136 | so_539250_ff_53136 | sta | 0.3 | last meaningful line 0.0 h ago (944/944 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_539250_tt_53136 | so_539250_tt_53136 | sta | 0.3 | last meaningful line 0.0 h ago (967/967 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 1.5 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.8 h ago (131/131 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-4077105 | dsdv_slice_c1x_C__t8 | abstract_exact | 20.9 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-874639 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-3726013 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 6.6 | last meaningful line 0.8 h ago (60/60 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8072 last 0.8156 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t5_att-4004549 | svc_hi_dsdv_svc_rs__t5_att | abstract_exact | 35.5 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.1 | overflow best 0.2985 last 0.2985 rows 47 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (1398/1398 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 0.8 | last meaningful line 0.1 h ago (413/413 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | hgiw_cl42fixfz_C | hgiw_cl42fixfz_C | - | 5.9 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 64.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-494614-0-check | ot-rb-494614-0-check | check | 0.5 | last meaningful line 0.0 h ago (6161/6161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 5.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 0.4 | last meaningful line 0.1 h ago (15228/15228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | ot-rb-673035-0-check | ot-rb-673035-0-check | check | 0.3 | last meaningful line 0.1 h ago (21071/21071 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-407401-29617 | 407401 | run | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | deck_pin | 1.2 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-520471-32325 | 520471 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-576409-17347 | 576409 | lb_1995_1995 | 0.4 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-587572-23446 | 587572 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-838781-14635 | 838781 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-839350-5805 | 839350 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-882674-11831 | 882674 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-884707-15892 | 884707 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | seamrev_04e0576d3f | seamrev_04e0576d3f | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | seamrev_2c31b8dcb8 | seamrev_2c31b8dcb8 | check | 0.4 | last meaningful line 0.3 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 0.3 | last meaningful line 0.1 h ago (1113/1113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 0.3 | last meaningful line 0.1 h ago (1133/1133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_EN_0__1-2320218 | kv3_bb_hg_EN_0__1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-2340328 | kv3_bb_hg_ES_3__2 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-2231504 | kv3_bb_hgi_WN_0__1 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_3__2-2213172 | kv3_bb_pc_ES_3__2 | 2_1_floorplan | 0.1 | repair_Viol best 8648 last 8648 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_bb_phy_ES_3__2-2297369 | kv3_bb_phy_ES_3__2 | 5_2_route | 0.0 | drt_violations best 94 last 94 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_1_place_gp_skip_io | 3.2 | overflow best 0.1362 last 0.1362 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-156816-8702 | 156816 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-210307-7374 | 210307 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3235637-14828 | 3235637 | route | 1.7 | last meaningful line 0.0 h ago (423/423 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_1dbfa7c48b | seamrev_1dbfa7c48b | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_6b21760596 | seamrev_6b21760596 | check | 0.0 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | seamrev_72c9d653d1 | seamrev_72c9d653d1 | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_8a0dd89be3 | seamrev_8a0dd89be3 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_a814bacd47 | seamrev_a814bacd47 | check | 0.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | seamrev_ca3f0a1be3 | seamrev_ca3f0a1be3 | check | 0.6 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | seamrev_cad15200cb | seamrev_cad15200cb | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2119414_ff_70875 | so_2119414_ff_70875 | sta | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2119414_tt_70875 | so_2119414_tt_70875 | sta | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-918812 | dsdv_slice_lepe_mu_C__t1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8482 last 0.8482 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1n-3218088 | kv3_pv_v1n | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | hat_gate_before_FF | 7.8 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (2598/2598 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | pregrt_ff_hold | 5.9 | repair_TNS best 254736 last 254736 rows 2252 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-636098 | slw_fe_v1 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (6401/6401 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-3145091 | slw_su_c | postcts_gate_TT | 11.0 | last meaningful line 0.2 h ago (824/824 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4014911 | slw_su_c | hat_gate_before_TT | 6.8 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 49.8 |  | NO-DATA: no log found |  |
| epyc8 | gallant_diffie | gallant_diffie | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | gallant_rosalind | gallant_rosalind | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | keen_sammet | keen_sammet | merged_1.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | ot-rb-2309478-0-check | ot-rb-2309478-0-check | check | 0.9 | last meaningful line 0.1 h ago (6181/6181 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-2772532-0-check | ot-rb-2772532-0-check | check | 0.6 | last meaningful line 0.1 h ago (15360/15360 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-2949148-0-check | ot-rb-2949148-0-check | check | 0.5 | last meaningful line 0.0 h ago (6165/6165 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2178136-16208 | 2178136 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3191300-9528 | 3191300 | lb_1995_1995 | 0.2 | last meaningful line 0.2 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2603344_ff_6960 | so_2603344_ff_6960 | env_provenance_check | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2603344_tt_6960 | so_2603344_tt_6960 | env_provenance_check | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2620498_ff_11966 | so_2620498_ff_11966 | sta | 0.7 | last meaningful line 0.1 h ago (73105/73105 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2620498_tt_11966 | so_2620498_tt_11966 | sta | 0.7 | last meaningful line 0.1 h ago (73170/73170 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3286524_ff_91441 | so_3286524_ff_91441 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3286524_tt_91441 | so_3286524_tt_91441 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | unruffled_mestorf | unruffled_mestorf | merged_1.m12 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-4106473 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1626329 | hd_lep0N | tt_setup_repair | 3.7 | repair_Violations best 14985 last 14985 rows 151 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (6500/6500 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (7106/7106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | tt_setup_repair | 1.4 | repair_Violations best 20 last 20 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 2.6 | last meaningful line 0.6 h ago (425/425 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 2.6 | last meaningful line 0.2 h ago (427/427 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | ot-rb-1906645-0-check | ot-rb-1906645-0-check | check | 0.1 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-644652-0-check | ot-rb-644652-0-check | check | 1.0 | last meaningful line 0.1 h ago (15368/15368 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1276308-24518 | 1276308 | macros_only_1 | 0.6 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1349429-3656 | 1349429 | check | 0.5 | last meaningful line 0.1 h ago (15368/15368 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1923445-21086 | 1923445 | kv3_hub_C | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | qp-vasweep | qp-vasweep | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | seamrev_ee90c78c0f | seamrev_ee90c78c0f | check | 0.1 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1326986_short_36c61bad9f | so_1326986_short_36c61bad9f | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1736923_ff_2574 | so_1736923_ff_2574 | sta | 0.2 | last meaningful line 0.0 h ago (23237/23237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1736923_tt_2574 | so_1736923_tt_2574 | sta | 0.2 | last meaningful line 0.0 h ago (23237/23237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_nk_diepads_76765eae | so_nk_diepads_76765eae | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_runs_kit4n_v2e_tiles_sample_plan | tiles_runs_kit4n_v2e_tiles_sample_plan | plan | 0.2 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.8 h ago (146/146 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 3.1 | last meaningful line 0.3 h ago (340/341 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 3.3 | overflow best 0.5985 last 0.5985 rows 36 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | ot-rb-1181784-2-check_digest | ot-rb-1181784-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 1.5 | last meaningful line 0.1 h ago (402797/402797 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | ot-rb-2716856-0-check | ot-rb-2716856-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-3099472-0-check | ot-rb-3099472-0-check | check | 1.3 | last meaningful line 0.1 h ago (118758/118758 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | otc-166903-5099 | 166903 | merged_1 | 2.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2511395-17276 | 2511395 | check | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-4004405-29189 | 4004405 | run | 2.4 |  | NO-DATA: empty log |  |
| intel2 | otc-522690-5267 | 522690 | run | 5.0 |  | NO-DATA: empty log |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 2.8 | last meaningful line 0.2 h ago (457/457 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | qcr3_q01ts | qcr3_q01ts | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1152936_ff_81937 | so_1152936_ff_81937 | sta | 0.6 | last meaningful line 0.1 h ago (386/386 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1152936_tt_81937 | so_1152936_tt_81937 | sta | 0.6 | last meaningful line 0.1 h ago (397/397 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2008556_ff_78796 | so_2008556_ff_78796 | sta | 0.3 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2008556_tt_78796 | so_2008556_tt_78796 | sta | 0.3 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2330244_short_0cfa3044f7 | so_2330244_short_0cfa3044f7 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2630406_pg_26865 | so_2630406_pg_26865 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3732711_ff_26022 | so_3732711_ff_26022 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | so_3732711_tt_26022 | so_3732711_tt_26022 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 10.4 | last meaningful line 0.8 h ago (403/404 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (397/413 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | selrange | 2.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-3301832 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v12-230135 | kv3_pv_v12 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-2678266 | kv3_pv_v3e | 3_5_place_dp | 3.9 | last meaningful line 0.2 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3n-229947 | kv3_pv_v3n | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1677 last 0.1677 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (299/299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 64.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1134617-0-check | ot-rb-1134617-0-check | check | 2.4 | last meaningful line 0.1 h ago (432578/432578 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 1.8 | last meaningful line 0.3 h ago (21202/21202 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 1.6 | last meaningful line 0.2 h ago (21197/21197 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 0.4 | last meaningful line 0.1 h ago (9027/9027 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-820225-0-check | ot-rb-820225-0-check | check | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_0 | 1.8 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_1 | 1.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-257921-20380 | 257921 | run | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-287074-20889 | 287074 | run | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3138335-22681 | 3138335 | lb_997_997 | 1.2 | last meaningful line 1.0 h ago (118/118 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-387383-5427 | 387383 | check | 0.5 | last meaningful line 0.3 h ago (184/184 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-396922-13374 | 396922 | run | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-4145606-19391 | 4145606 | check | 3.0 | last meaningful line 2.8 h ago (199/199 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964-ins | s2eco-dp_phy_bridge__8_12-192964-ins | s2close.queue | 2.9 | last meaningful line 2.8 h ago (6/6 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 0.7 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_20a9aaf968 | seamrev_20a9aaf968 | check | 0.1 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | seamrev_43473330df | seamrev_43473330df | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_b53d0bdc95 | seamrev_b53d0bdc95 | check | 1.7 | last meaningful line 1.5 h ago (132/132 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | seamrev_f07356532e | seamrev_f07356532e | check | 0.3 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_3541020_short_96906eca8b | so_3541020_short_96906eca8b | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_587232_ff_83732 | so_587232_ff_83732 | sta | 0.4 | last meaningful line 0.0 h ago (1002/1002 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_587232_tt_83732 | so_587232_tt_83732 | sta | 0.4 | last meaningful line -0.0 h ago (1656/1656 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_614883_ff_24902 | so_614883_ff_24902 | sta | 0.4 | last meaningful line -0.0 h ago (53926/53926 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_614883_tt_24902 | so_614883_tt_24902 | sta | 0.4 | last meaningful line 0.0 h ago (58514/58514 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | so_772981_ff_2391 | so_772981_ff_2391 | sta | 0.3 | last meaningful line 0.0 h ago (936/936 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_772981_tt_2391 | so_772981_tt_2391 | sta | 0.3 | last meaningful line 0.0 h ago (945/945 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | s81dk_col_h10_r1__t1__cl95b37463__pv74ebbc00_abs | s81dk_col_h10_r1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h10_r1__t1__cl95b37463__pv86f5e3b9_abs | s81dk_col_h10_r1__t1 | col_h10_r1__t1__cl95b37463__pv86f5e3b9 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895_abs | s81dk_col_h10_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-676672-10520 | 676672 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-74210-10906 | 74210 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-776080-19361 | 776080 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-3734701 | s2eco-dp_col_h9_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1683182 | s2eco-dp_col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531_abs | s81dk_col_h10_r0_p1__t1 | col_h9_r0_p4__t1__cl8ef405e8__pv70731479 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531_bm | s81dk_col_h10_r0_p1__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p4__t1__cl8ef405e8__pv70731479_abs | s81dk_col_h9_r0_p4__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-1001101 | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664-ins | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r0_p2__t1__cl0045af7b__pve183b536_abs | s81dk_col_h9_r0_p2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-9964-18371 | 9964 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_1_grt | 7.6 | last meaningful line 0.7 h ago (1846/1950 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 7.4 | last meaningful line 0.9 h ago (681/681 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 7.5 | last meaningful line 0.3 h ago (470/470 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 8.1 | last meaningful line 0.2 h ago (463/463 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-pvt_eco_r19h-3196652 | s2eco-pvt_eco_r19h | route | 10.0 | last meaningful line 0.2 h ago (484/484 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |

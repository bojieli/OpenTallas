# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 14:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 183, 'NO-DATA': 36, 'KEEP': 9, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 19.8 | drt_violations best 1112 last 4594 rows 18 | before-window best 54379, window best 1112 | R5 iteration 15 report: 1116 o | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 5.1 | overflow best 0.2121 last 0.2554 rows 496 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.9 | overflow best 0.5746 last 0.808 rows 27 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 3.5 | overflow best 0.2 last 0.2 rows 46 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.8 | overflow best 0.6398 last 0.9309 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 1_2_yosys | 1.7 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-2258623 | kv3_bb_hg_EN_0__1 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (2241/2241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 3.2 | last meaningful line 0.5 h ago (336/336 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 5.1 | overflow best 0.9622 last 0.9622 rows 31 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5709/5710 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.2 | overflow best 0.2962 last 0.5775 rows 461 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (1405/1743 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 4.9 | drt_violations best 84154 last 84154 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | tt_setup_repair_grt | 0.2 | last meaningful line -0.0 h ago (1222/1222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.4502 last 0.4502 rows 32 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.6972 last 0.6972 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.0 | overflow best 0.6397 last 0.6404 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | ot-rb-3633266-0-check | ot-rb-3633266-0-check | check | 1.7 | last meaningful line 0.1 h ago (16641/16641 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 5.1 | last meaningful line 0.1 h ago (673/673 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-2223538-14796 | 2223538 | geom_eol | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2224302-24905 | 2224302 | geom_eol | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2225213-19273 | 2225213 | geom_eol | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2271447-19732 | 2271447 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2309968-31989 | 2309968 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2322826-31577 | 2322826 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2342113-30447 | 2342113 | kv3_pv_v8-a680015b3b2d | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81dk_svc_hi_dsdv_svc_rs__t3_abs | s81dk_svc_hi_dsdv_svc_rs__t3_abs | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | s81dk_svc_hi_dsdv_svc_rs__t5_att_bm | s81dk_svc_hi_dsdv_svc_rs__t5_att_bm | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 27.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 27.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3554265 | dsdv_slice_c1x_C__t9 | 3_2_place_iop | 3.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3673575 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.3 | last meaningful line 0.1 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.9127 last 0.9127 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_pc_ES_3__2-2454750 | kv3_bb_pc_ES_3__2 | 5_2_route | 1.3 | drt_violations best 10165 last 10165 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_pc_WS_3__2-2655307 | kv3_bb_pc_WS_3__2 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-2446548 | kv3_pv_v1 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_5_place_dp | 4.0 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | selrange | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-street_stn__8e43bc66-3857399 | street_stn__8e43bc66 | 3_4_place_resized | 0.4 | repair_Remaining best 25878 last 25878 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 4.9 | overflow best 0.3167 last 0.3167 rows 36 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 8.8 | last meaningful line 3.3 h ago (85/85 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p2_bm | kvdk_kv3_hg_v1p2_bm | kv3_hg_v1p3__r838481cd7 | 0.6 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvdk_kv3_hg_v1p3__r838481cd7_bm | kvdk_kv3_hg_v1p3__r838481cd7_bm | kv3_hg_v1p3__r838481cd7 | 0.6 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 67.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-0-check | ot-rb-2182879-0-check | check | 1.5 | last meaningful line 0.2 h ago (21131/21131 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-2-check_digest | ot-rb-4156837-2-check_digest | check_digest | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 1.2 | last meaningful line 0.0 h ago (621/621 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3770839-29572 | 3770839 | dump | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3959333-10901 | 3959333 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-4007879-20788 | 4007879 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-4129164-8860 | 4129164 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4174598-6524 | 4174598 | plant2_bbef | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-73181-32218 | 73181 | route | 0.1 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-75828-18326 | 75828 | plant2_bbef | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-97231-17780 | 97231 | dump | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 3.8 | last meaningful line 0.1 h ago (720/720 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 2.1 | last meaningful line 0.2 h ago (432577/432577 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | s81c911-wrP | s81c911-wrP | checkP | 0.8 | last meaningful line 0.1 h ago (432425/432425 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | so_108419_ff_83973 | so_108419_ff_83973 | sta | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_108419_tt_83973 | so_108419_tt_83973 | sta | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_260198_short_ee006cb494 | so_260198_short_ee006cb494 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_65893_ff_25832 | so_65893_ff_25832 | sta | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_65893_tt_25832 | so_65893_tt_25832 | sta | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_98598_ff_4461 | so_98598_ff_4461 | sta | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_98598_tt_4461 | so_98598_tt_4461 | sta | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | strange_shirley | strange_shirley | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.4 | overflow best 0.6354 last 0.6354 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | selrange | 1.7 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.8 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_5_place_dp | 2.8 | repair_Violations best 2738 last 2794 rows 111 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.6 | repair_Violations best 2.12988e+06 last 2.12988e+06 rows 20 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.9 | last meaningful line 1.2 h ago (1540/2547 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 3.3 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 66.8 |  | NO-DATA: no log found |  |
| epyc14 | loving_driscoll | loving_driscoll | apply | 0.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | ot-rb-1790319-0-digest | ot-rb-1790319-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 3.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 8.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-2-check_digest | ot-rb-531052-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1441049-20010 | 1441049 | drv | 2.0 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1956602-24676 | 1956602 | drv | 1.4 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2849001-16588 | 2849001 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2925499-32465 | 2925499 | check | 0.2 | last meaningful line 0.2 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3061967-23492 | 3061967 | run2 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged_0 | 3.7 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 0.4 | last meaningful line 0.1 h ago (216875/216875 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 2.3 | last meaningful line 0.8 h ago (3929/3929 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 2.3 | last meaningful line 0.6 h ago (5056/5056 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | so_2484486_short_bb62c184d3 | so_2484486_short_bb62c184d3 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 2.8 | last meaningful line 0.3 h ago (3939/3939 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 2.8 | last meaningful line 0.3 h ago (5061/5061 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 10.1 | last meaningful line 0.5 h ago (773/773 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-1506670 | kv3_bb_hg_ES_3__2 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (290/305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (199/214 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 1.6 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 1.6 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (294/295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 5.7 | overflow best 0.2977 last 0.2977 rows 238 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.7 | overflow best 0.5603 last 0.5603 rows 22 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.6 | overflow best 0.5593 last 0.5677 rows 9 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.6 | repair_Violations best 208629 last 208629 rows 55 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | ot-rb-1693179-0-check | ot-rb-1693179-0-check | check | 0.8 | last meaningful line 0.2 h ago (21415/21415 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-2469922-1-check_digest | ot-rb-2469922-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 1.7 | last meaningful line 0.2 h ago (2545/2545 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-256075-8997 | 256075 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3317367-19503 | 3317367 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3338403-22397 | 3338403 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3353519-16151 | 3353519 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3385843-29515 | 3385843 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 6.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | sad_poincare | sad_poincare | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-3135024 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.4651 last 0.4651 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-2064686 | hd_lep0N | 5_2_route | 0.9 | last meaningful line 0.1 h ago (367/368 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | pregrt_ff_hold | 0.4 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.4 h < 2.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | postcts_gate_FF | 10.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | postcts_gate_FF | 10.6 | last meaningful line 0.2 h ago (1856/1856 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | tt_setup_repair_grt | 8.4 | last meaningful line 0.0 h ago (1205/1205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-295877 | slw_hc2 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-2595087 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.6 | repair_Violations best 363 last 363 rows 78 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 52.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1296473-0-check | ot-rb-1296473-0-check | check | 1.4 | last meaningful line 0.2 h ago (16635/16635 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | ot-rb-3060915-0-check | ot-rb-3060915-0-check | check | 0.4 | last meaningful line 0.1 h ago (21121/21121 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3723088-17285 | 3723088 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0f15758789 | seamrev_0f15758789 | check | 0.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3266277_ff_9043 | so_3266277_ff_9043 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_3266277_tt_9043 | so_3266277_tt_9043 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 4.4 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.6 | last meaningful line 2.3 h ago (776/1783 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3789568 | hd_lep0N | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-3655909 | sle_su_c | 3_3_place_gp | 1.2 | overflow best 0.0996 last 0.0996 rows 43 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | tt_setup_repair | 5.2 | repair_TNS best 825237 last 825237 rows 286 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (1087/1087 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | postcts_gate_TT | 3.9 | last meaningful line 0.0 h ago (39079/39079 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3371653 | slw_su_c | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8711/8711 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 5.1 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 5.1 | last meaningful line 0.4 h ago (433/433 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | kvdk_kv3_pc_v1__cl4ea58a5c__r884969661_bm | kvdk_kv3_pc_v1 | kv3_hub_Ei | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-724883-0-check | ot-rb-724883-0-check | check | 0.3 | last meaningful line 0.0 h ago (410741/410741 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1056493-358 | 1056493 | move2 | 0.0 | repair_Violations best 70 last 70 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | otc-1107971-26487 | 1107971 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-208019-18078 | 208019 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 1.7 | last meaningful line 0.2 h ago (660/660 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 0.5 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-965679-6155 | 965679 | run | 0.1 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.7731 last 0.7731 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-glue-1346170 | glue | hold_gate | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 5.6 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.8 | last meaningful line 1.8 h ago (53/53 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.4 | last meaningful line 1.0 h ago (76/76 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | ot-rb-1102957-2-check_gaps | ot-rb-1102957-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-1377053-0-check | ot-rb-1377053-0-check | check | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 4.0 | last meaningful line 0.9 h ago (402807/402807 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 2.4 | last meaningful line 0.1 h ago (2536/2536 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | ot-rb-4710-0-check | ot-rb-4710-0-check | check | 0.5 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | ot-rb-937060-0-check | ot-rb-937060-0-check | check | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | lb_1995_1995 | 1.6 | last meaningful line 1.5 h ago (185/185 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 4.4 |  | NO-DATA: no log found |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-627776-13224 | 627776 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-756221-27219 | 756221 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 5.3 | last meaningful line 0.4 h ago (510/510 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | s81dk_ot_s81sl_leaf__t50_bm | s81dk_ot_s81sl_leaf__t50_bm | ot_s81sl_leaf__t50 | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1469872_short_0136c2c909 | so_1469872_short_0136c2c909 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1488804_ff_21844 | so_1488804_ff_21844 | sta | 0.0 | last meaningful line 0.0 h ago (3142/3142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_1488804_tt_21844 | so_1488804_tt_21844 | sta | 0.0 | last meaningful line 0.0 h ago (3140/3140 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_706735_short_669da61abd | so_706735_short_669da61abd | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_748677_short_bbef4a64f1 | so_748677_short_bbef4a64f1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t1_12_a1 | tiles_runs_sample_rt_tiles_t1_12_a1 | drt | 0.1 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.4 | last meaningful line 2.3 h ago (410/1417 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.6 | last meaningful line 2.5 h ago (414/1421 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | selrange | 2.6 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | selrange | 1.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 4.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 5.6 | last meaningful line 0.2 h ago (6623/6623 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (402/406 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 5.3 | last meaningful line 1.8 h ago (436/1451 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 67.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1326896-0-check | ot-rb-1326896-0-check | check | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 4.3 | last meaningful line 0.2 h ago (21216/21216 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 4.1 | last meaningful line 0.2 h ago (21213/21213 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 2.9 | last meaningful line 0.2 h ago (9165/9165 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | ot-rb-780473-0-check | ot-rb-780473-0-check | check | 0.4 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1165187-31319 | 1165187 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1360683-11748 | 1360683 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-171307-28186 | 171307 | - | 0.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 2.1 | last meaningful line 2.0 h ago (185/185 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_3 | 4.3 | last meaningful line 0.1 h ago (212/212 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_3 | 4.2 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | macros_only_3 | 1.9 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 3.7 |  | NO-DATA: no log found |  |
| intel3 | otc-3941165-16782 | 3941165 | check | 1.0 | last meaningful line 0.8 h ago (125/125 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 1.3 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 3.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | seamrev_1e12398423 | seamrev_1e12398423 | regrid2 | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | seamrev_5d3a68b292 | seamrev_5d3a68b292 | check | 0.8 | last meaningful line 0.8 h ago (161/161 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | seamrev_bb09e4ef31 | seamrev_bb09e4ef31 | regrid2 | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 2.3 | last meaningful line -0.0 h ago (98914/98914 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 2.3 | last meaningful line -0.0 h ago (112402/112402 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | so_3488086_ff_11653 | so_3488086_ff_11653 | sta | 1.3 | last meaningful line 0.2 h ago (2610/2610 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_3488086_tt_11653 | so_3488086_tt_11653 | sta | 1.3 | last meaningful line 0.2 h ago (2611/2611 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | so_503396_ff_66031 | so_503396_ff_66031 | sta | 0.6 | last meaningful line 0.2 h ago (1873/1873 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | so_503396_tt_66031 | so_503396_tt_66031 | sta | 0.6 | last meaningful line 0.2 h ago (1895/1895 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | tiles_runs_sample_rt_tiles_t12_19_a1 | tiles_runs_sample_rt_tiles_t12_19_a1 | drt | 0.3 | last meaningful line 0.0 h ago (734/734 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-28469-27829 | 28469 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-676672-10520 | 676672 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553-ins | s2eco-dp_col_h9_r0_p4__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593-ins | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97_bm | s81dk_col_h10_r0_p1__t1 | col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h10_r2__t1__clac068e56_bm | s81dk_col_h10_r2__t1 | col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81dk_col_h10_r1__t1__cl95b37463__pva3a8bfd1_bm | s81dk_col_h10_r1__t1 | ot_s81sl_leaf__t50 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 8.1 | last meaningful line 0.4 h ago (835633/835633 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 6.1 | last meaningful line 0.4 h ago (673/673 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 4.0 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 9.9 | last meaningful line 0.1 h ago (735/735 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 10.0 | last meaningful line 0.4 h ago (480/480 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 10.6 | last meaningful line 0.0 h ago (527/527 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 12.9 | drt_violations best 432355 last 432355 rows 1 | before-window best 432355, window best 432355 | PROGRESS: drt_violations: active iteration at 397070 < best completed total 432355 (in-ite |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'YOUNG': 174, 'NO-DATA': 37, 'KEEP': 11, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 19.6 | drt_violations best 1112 last 4594 rows 18 | before-window best 65802, window best 1112 | R5 iteration 15 report: 1116 o | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 4.9 | overflow best 0.2121 last 0.2512 rows 436 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.6 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.8 last 0.8121 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 3.6 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.7731 last 0.8031 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v5e-3109748 | kv3_pv_v5e | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (405/1416 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-3424281 | kv3_pv_v7 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1565/1565 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 2.9 | last meaningful line 0.3 h ago (336/336 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 4.9 | overflow best 0.9794 last 0.9794 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5355/5355 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.0 | overflow best 0.2962 last 0.5941 rows 416 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (380/381 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.6472 last 0.6472 rows 22 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 2.7 | overflow best 0.7249 last 0.7249 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-3633266-0-check | ot-rb-3633266-0-check | check | 1.5 | last meaningful line 0.1 h ago (16637/16637 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1783345-2973 | 1783345 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 4.9 | last meaningful line 0.2 h ago (671/671 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 27.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 27.6 |  | NO-DATA: no log found |  |
| epyc10 | tiles_runs_sample_rt_tiles_t0_5_a1 | tiles_runs_sample_rt_tiles_t0_5_a1 | drt | 0.1 | last meaningful line 0.0 h ago (714/714 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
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
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.1 | overflow best 0.6894 last 0.7825 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3858018 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 3.7 | repair_Violations best 37163 last 37163 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | selrange | 1.4 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-127131 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.2 | last meaningful line 0.2 h ago (254/254 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8065 last 0.8065 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_5_place_dp | 2.5 | repair_Violations best 2756 last 2770 rows 82 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.3 | repair_Violations best 2.25485e+06 last 2.25485e+06 rows 18 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (1540/1544 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 3.0 | last meaningful line 0.6 h ago (423/423 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 66.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1790319-0-digest | ot-rb-1790319-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 7.7 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-531052-0-check | ot-rb-531052-0-check | check | 2.7 | last meaningful line 0.1 h ago (15377/15377 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-1441049-20010 | 1441049 | drv | 1.7 | last meaningful line 0.1 h ago (325/325 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1956602-24676 | 1956602 | drv | 1.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2666661-2972 | 2666661 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2789271-9150 | 2789271 | geom_eol | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2789621-7593 | 2789621 | geom_eol | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2849001-16588 | 2849001 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged_2 | 3.5 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 0.1 | last meaningful line 0.0 h ago (216858/216858 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 2.1 | last meaningful line 0.5 h ago (3929/3929 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 2.1 | last meaningful line 0.3 h ago (5056/5056 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | so_2484486_ff_46976 | so_2484486_ff_46976 | sta | 0.5 | last meaningful line -0.0 h ago (38963/38963 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_2484486_tt_46976 | so_2484486_tt_46976 | sta | 0.5 | last meaningful line -0.0 h ago (42511/42511 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 2.5 | last meaningful line 0.1 h ago (3939/3939 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 2.5 | last meaningful line 0.1 h ago (5061/5061 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 9.9 | last meaningful line 0.3 h ago (773/773 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-1506670 | kv3_bb_hg_ES_3__2 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 1.3 | last meaningful line 0.0 h ago (288/289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 1.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 5.4 | overflow best 0.3109 last 0.506 rows 205 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.4 | overflow best 0.5989 last 0.5989 rows 4 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.3 | overflow best 0.5925 last 0.5925 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.3 | repair_Violations best 231244 last 231244 rows 49 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | ot-rb-1693179-0-check | ot-rb-1693179-0-check | check | 0.5 | last meaningful line 0.0 h ago (21413/21413 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | ot-rb-2469922-0-check | ot-rb-2469922-0-check | check | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 1.4 | last meaningful line 0.2 h ago (2543/2543 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1571733-8707 | 1571733 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-256075-8997 | 256075 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2853121-19323 | 2853121 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 5.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 4.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2091326_ff_28687 | so_2091326_ff_28687 | sta | 0.4 | last meaningful line 0.1 h ago (973/973 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2091326_tt_28687 | so_2091326_tt_28687 | sta | 0.4 | last meaningful line -0.0 h ago (10318/10318 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (75/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-3135024 | cbn_q00 | 2_1_floorplan | 0.1 | repair_Viol best 610 last 610 rows 307 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-2708119 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.9 | overflow best 0.5898 last 0.6927 rows 58 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-2064686 | hd_lep0N | 5_2_route | 0.7 | last meaningful line 0.3 h ago (363/364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (1957/1957 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | postcts_gate_TT | 10.1 | last meaningful line -0.0 h ago (81602/81602 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | postcts_gate_FF | 10.4 | last meaningful line 0.0 h ago (1850/1850 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | 5_1_grt | 8.1 | last meaningful line 0.3 h ago (1736/1753 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-295877 | slw_hc2 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-2595087 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.4 | repair_Violations best 1367 last 1367 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 52.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-1296473-0-check | ot-rb-1296473-0-check | check | 1.1 | last meaningful line 0.2 h ago (16633/16633 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-3060915-0-check | ot-rb-3060915-0-check | check | 0.2 | last meaningful line 0.1 h ago (21002/21002 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2808578_short_b46255cf0c | so_2808578_short_b46255cf0c | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3266277_ff_9043 | so_3266277_ff_9043 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3266277_tt_9043 | so_3266277_tt_9043 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 4.2 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.4 | last meaningful line 2.0 h ago (776/1783 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-3789568 | hd_lep0N | 3_3_place_gp | 0.9 | overflow best 0.1024 last 0.2808 rows 123 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_su_c-3655909 | sle_su_c | 3_3_place_gp | 1.0 | overflow best 0.3295 last 0.3295 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | tt_setup_repair | 5.0 | last meaningful line 0.0 h ago (438/438 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 5_1_grt | 2.5 | repair_Remaining best 483 last 483 rows 159 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | postcts_gate_TT | 3.6 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3371653 | slw_su_c | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8682/8682 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_4_place_resized | 2.8 | last meaningful line 0.1 h ago (487/487 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1015241 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 4.8 | last meaningful line 0.6 h ago (431/431 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 4.8 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | kvdk_kv3_hgi_v8_abs | kvdk_kv3_hgi_v8_abs | kv3_hgi_v8 | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-724883-0-check | ot-rb-724883-0-check | check | 0.0 | last meaningful line -0.0 h ago (410457/410457 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-208019-18078 | 208019 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 1.4 | last meaningful line 0.2 h ago (658/658 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-590834-20899 | 590834 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-590962-16536 | 590962 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-591072-5587 | 591072 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-646421-7341 | 646421 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-702773-3724 | 702773 | t7fp.apply_dpl | 0.1 | repair_Violations best 5977 last 5977 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 2_4_floorplan_pdn | 3.1 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 5.4 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (269/269 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.5 | last meaningful line 1.5 h ago (53/53 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.2 | last meaningful line 0.8 h ago (76/76 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | hopeful_wilson | hopeful_wilson | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 3.8 | last meaningful line 0.6 h ago (402807/402807 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 2.1 | last meaningful line 0.4 h ago (2534/2534 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | ot-rb-4091068-0-check | ot-rb-4091068-0-check | check | 0.3 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-4125545-1-check_digest | ot-rb-4125545-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-4710-0-check | ot-rb-4710-0-check | check | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3779866-15243 | 3779866 | lb_997_997 | 0.4 | last meaningful line 0.3 h ago (113/113 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-627776-13224 | 627776 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | otc-756221-27219 | 756221 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 5.0 | last meaningful line 0.2 h ago (510/510 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | so_3652650_short_85583f4ccb | so_3652650_short_85583f4ccb | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_706735_tt_50948 | so_706735_tt_50948 | sta | 1.6 | last meaningful line 0.2 h ago (99305/99305 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_748677_ff_81028 | so_748677_ff_81028 | sta | 1.5 | last meaningful line 0.2 h ago (85360/85360 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.1 | last meaningful line 2.0 h ago (410/1417 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.4 | last meaningful line 2.2 h ago (414/1421 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | selrange | 2.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | selrange | 1.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 4.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (6616/6616 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 5.1 | last meaningful line 1.5 h ago (436/1449 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 67.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 4.1 | last meaningful line 0.2 h ago (21214/21214 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | ot-rb-2550620-0-check | ot-rb-2550620-0-check | check | 3.8 | last meaningful line 0.2 h ago (21211/21211 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | ot-rb-488856-2-check_gaps | ot-rb-488856-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 2.7 | last meaningful line 0.1 h ago (9163/9163 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | ot-rb-780473-0-check | ot-rb-780473-0-check | check | 0.2 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-171307-28186 | 171307 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 1.9 | last meaningful line 1.8 h ago (185/185 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_3 | 4.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | macros_only_3 | 3.9 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | macros_only_3 | 1.6 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2785624-8484 | 2785624 | lb_1995_1995 | 1.4 | last meaningful line 1.3 h ago (120/120 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-3113894-19874 | 3113894 | run | 1.3 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 3.5 |  | NO-DATA: no log found |  |
| intel3 | otc-3941165-16782 | 3941165 | check | 0.8 | last meaningful line 0.5 h ago (125/125 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 1.0 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 2.9 | last meaningful line 0.2 h ago (403/403 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | seamrev_1e12398423 | seamrev_1e12398423 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | seamrev_5d3a68b292 | seamrev_5d3a68b292 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | seamrev_bb09e4ef31 | seamrev_bb09e4ef31 | regrid2 | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 2.1 | last meaningful line 0.3 h ago (1917/1917 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | so_1633371_tt_43940 | so_1633371_tt_43940 | sta | 2.1 | last meaningful line 0.3 h ago (2164/2164 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | so_3488086_ff_11653 | so_3488086_ff_11653 | sta | 1.0 | last meaningful line 0.2 h ago (2604/2604 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_3488086_tt_11653 | so_3488086_tt_11653 | sta | 1.0 | last meaningful line 0.2 h ago (2605/2605 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | so_503396_ff_66031 | so_503396_ff_66031 | sta | 0.3 | last meaningful line 0.0 h ago (1058/1058 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | so_503396_tt_66031 | so_503396_tt_66031 | sta | 0.3 | last meaningful line 0.0 h ago (1059/1059 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | tiles_runs_sample_rt_tiles_t12_19_a1 | tiles_runs_sample_rt_tiles_t12_19_a1 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pv06a1adf6_bm | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pv9e92407b_abs | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_col_h9_r2__t1__clce45cab5__pvfb42a1ad_abs | s81dk_col_h9_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-28469-27829 | 28469 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-676672-10520 | 676672 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r0_p3__t1__cl0cd90c0e__pv13474472_abs | s81dk_col_h9_r0_p3__t1 | col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | s81dk_col_h9_r0_p5__t1__pvc93af856_abs | s81dk_col_h9_r0_p5__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593-ins | s2eco-dp_col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h9_r1__t1__cl49d7a23e__pvb2dac3cf_abs | s81dk_col_h9_r1__t1 | col_h9_r1__t1__cl49d7a23e__pvb2dac3cf | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 3.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 8.1 | last meaningful line 0.4 h ago (835633/835633 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 6.1 | last meaningful line 0.4 h ago (673/673 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 9.7 | last meaningful line 0.6 h ago (733/733 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 9.7 | last meaningful line 0.2 h ago (480/480 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 10.3 | last meaningful line 0.1 h ago (475/475 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 12.6 | drt_violations best 432355 last 432355 rows 1 | before-window best 432355, window best 432355 | PROGRESS: drt_violations: active iteration at 397070 < best completed total 432355 (in-ite |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-24 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 158, 'NO-DATA': 36, 'KEEP': 17, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-3328735 | dsdv_slice_c1x_C__t4 | 5_2_route | 20.1 | drt_violations best 1112 last 4594 rows 18 | before-window best 54379, window best 1112 | R5 iteration 15 report: 1116 o | DRT-BOX-STALL: iteration 15 report: 1116 of 1122 markers inside one 100 um box at x350 y200 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-hd_lep0N-3135886 | hd_lep0N | 5_1_grt | 0.6 | grt rounds 2 overflow 5:8486 -> 10:2022 | GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-2023034 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 5.4 | overflow best 0.2121 last 0.2707 rows 553 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t10-3938547 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 4.1 | overflow best 0.4674 last 0.4674 rows 81 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-399907 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.8 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t8-3997857 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 4.1 | overflow best 0.552 last 0.7229 rows 54 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-3747727 | dsdv_slice_c3x_C__t1 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-483498 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.7 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_hg_ES_4__3-2278164 | kv3_bb_hg_ES_4__3 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_bb_pv_S_4e__pv_S_3e-2015342 | kv3_bb_pv_S_4e__pv_S_3e | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1002181 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 3.4 | last meaningful line 0.8 h ago (336/336 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-1990434 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 5.4 | overflow best 0.8678 last 0.8678 rows 46 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-933941 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.5 | overflow best 0.2962 last 0.5686 rows 503 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t30-4148780 | ot_s81sl_leaf__t30 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1811/1811 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_fe_v2-2398566 | sle_fe_v2 | 5_2_route | 5.2 | drt_violations best 84154 last 84154 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__cl95cd1d0c-2000156 | slw_fe_v1 | hat_gate_before_FF | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-4021632 | svc_lo_dsdv_svc_rs__t1 | 3_2_place_iop | 4.1 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t2-2650246 | svc_lo_dsdv_svc_rs__t2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-1508990 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 3.2 | overflow best 0.4804 last 0.4804 rows 32 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-1399110 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.2 | overflow best 0.5628 last 0.5628 rows 28 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | kvdk_kv3_pc_v1__cl7f648944__r8b2213035_bm | kvdk_kv3_pc_v1 | kv3_pc_v1__cl7f648944__r8b2213035 | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-3633266-2-check_digest | ot-rb-3633266-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2021435-11795 | 2021435 | route | 5.4 | last meaningful line 0.4 h ago (673/673 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | otc-2816950-2615 | 2816950 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2920250_ff_13825 | so_2920250_ff_13825 | - | 28.1 |  | NO-DATA: no log found |  |
| epyc10 | so_2920250_tt_13825 | so_2920250_tt_13825 | - | 28.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1722938 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.2948 last 0.2948 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_bb_pc_ES_3__2-2454750 | kv3_bb_pc_ES_3__2 | 5_2_route | 1.8 | drt_violations best 910 last 910 rows 2 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_bb_pc_WS_3__2-2655307 | kv3_bb_pc_WS_3__2 | 5_2_route | 1.7 | drt_violations best 10826 last 10826 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1-2446548 | kv3_pv_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2728639 | kv3_pv_v3 | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-phy_bridge__eng-189473 | phy_bridge__eng | 5_2_route | 0.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1498047 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.4 | last meaningful line 0.0 h ago (809/809 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-59739 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 9.3 | last meaningful line 3.8 h ago (85/85 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | h1link_E1b_tt | h1link_E1b_tt | sta_link | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 67.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2182879-0-check | ot-rb-2182879-0-check | check | 2.0 | last meaningful line 0.1 h ago (21139/21139 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | ot-rb-330904-0-check | ot-rb-330904-0-check | check | 0.4 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | ot-rb-4156837-3-check_gaps | ot-rb-4156837-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-199992-30267 | 199992 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2612591-28855 | 2612591 | route | 1.7 | last meaningful line 0.2 h ago (623/623 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-415339-22999 | 415339 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-456688-14951 | 456688 | dump | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-616328-27162 | 616328 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-631704-21234 | 631704 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-73181-32218 | 73181 | route | 0.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-825702-86 | 825702 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-97231-17780 | 97231 | dump | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-kv3_hub_Ei-2710692 | s2eco-kv3_hub_Ei | route | 4.3 | last meaningful line 0.2 h ago (724/724 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | s81c911-wrA13 | s81c911-wrA13 | check | 2.6 | last meaningful line 0.1 h ago (432583/432583 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | s81c911-wrP | s81c911-wrP | checkP | 1.4 | last meaningful line 0.2 h ago (432577/432577 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | so_108419_pg_83973 | so_108419_pg_83973 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-3532596 | dsdv_slice_c1x_C__t3 | 3_4_place_resized | 4.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2883265 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t5-1706373 | dsdv_slice_c1x_C__t5 | selrange | 1.9 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t8-1552547 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2166649 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (533/533 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3-652655 | kv3_pv_v3 | 3_5_place_dp | 3.0 | repair_Violations best 2734 last 2760 rows 137 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-17142 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.8 | repair_Violations best 1.98856e+06 last 1.98856e+06 rows 23 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-3914819 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (1540/2547 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | elegant_raman | elegant_raman | apply | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | heuristic_hofstadter | heuristic_hofstadter | pack_after | 0.2 |  | NO-DATA: empty log |  |
| epyc14 | hgeo_h29e_route | hgeo_h29e_route | route2 | 3.5 | last meaningful line 0.4 h ago (425/425 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 67.0 |  | NO-DATA: no log found |  |
| epyc14 | modest_mcclintock | modest_mcclintock | pack_after | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | ot-rb-488349-1-check | ot-rb-488349-1-check | - | 3.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-508393-0-check | ot-rb-508393-0-check | - | 8.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2849001-16588 | 2849001 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2925499-32465 | 2925499 | check | 0.5 | last meaningful line 0.3 h ago (219/219 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3127214-1535 | 3127214 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3160802-28408 | 3160802 | check | 0.2 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3251793-8457 | 3251793 | route | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3291801-6861 | 3291801 | run_a | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3294500-30534 | 3294500 | dump | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4091278-1678 | 4091278 | merged_2 | 4.0 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | s81c911-ndr2 | s81c911-ndr2 | check | 0.6 | last meaningful line 0.1 h ago (217029/217029 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | so_1052106_ff_40515 | so_1052106_ff_40515 | sta | 2.6 | last meaningful line 0.2 h ago (3935/3935 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | so_1052106_tt_40515 | so_1052106_tt_40515 | sta | 2.6 | last meaningful line 0.2 h ago (5062/5062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | so_1790319_pg_82424 | so_1790319_pg_82424 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_670034_ff_60431 | so_670034_ff_60431 | sta | 3.0 | last meaningful line 0.5 h ago (3939/3939 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | so_670034_tt_60431 | so_670034_tt_60431 | sta | 3.0 | last meaningful line 0.5 h ago (5061/5061 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-498842 | dsdv_slice_kv512_C__t1 | 5_2_route | 10.4 | last meaningful line 0.8 h ago (774/775 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_ES_3__2-1506670 | kv3_bb_hg_ES_3__2 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hg_WN_0__1-2096937 | kv3_bb_hg_WN_0__1 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_EN_0__1-239434 | kv3_bb_hgi_EN_0__1 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_hgi_WN_0__1-247987 | kv3_bb_hgi_WN_0__1 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (298/299 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_EN_0__1-4157791 | kv3_bb_pc_EN_0__1 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_ES_4__3-4158389 | kv3_bb_pc_ES_4__3 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WN_0__1-4158636 | kv3_bb_pc_WN_0__1 | 5_2_route | 1.9 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_bb_pc_WS_4__3-237745 | kv3_bb_pc_WS_4__3 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-366850 | kv3_pv_v1n | 3_3_place_gp | 5.9 | overflow best 0.2977 last 0.35 rows 272 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3710853 | kv3_pv_v7e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1959356 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.9 | overflow best 0.2552 last 0.2645 rows 40 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2191078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 2.8 | overflow best 0.4437 last 0.4437 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-184073 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.8 | repair_Violations best 187392 last 187392 rows 61 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | ot-rb-1693179-0-check | ot-rb-1693179-0-check | check | 1.0 | last meaningful line 0.1 h ago (21417/21417 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | ot-rb-4082967-0-check | ot-rb-4082967-0-check | check | 1.9 | last meaningful line 0.1 h ago (2547/2547 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-256075-8997 | 256075 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-3526150-22029 | 3526150 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3795608-9172 | 3795608 | apply | 0.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3857453-8683 | 3857453 | run | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-3910781-3514 | 3910781 | kv3_pv_v6n-e4071e3b6f43 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3925375-29947 | 3925375 | kv3_pv_v6n-e4071e3b6f43 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs-2462902 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t1_rs | - | 6.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4_att-2464951 | s2eco-dp_svc_hi_dsdv_svc_rs__t4_att | - | 5.4 |  | NO-DATA: no log found |  |
| epyc7 | sad_poincare | sad_poincare | short | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-3135024 | cbn_q00 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3227134 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-2064686 | hd_lep0N | 5_2_route | 1.2 | last meaningful line 0.2 h ago (369/370 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-3951989 | hd_lep0N | tt_setup_repair | 0.1 | repair_Remaining best 101775 last 101775 rows 190 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-341533 | sle_st_b_v1 | postcts_gate_FF | 10.6 | last meaningful line 0.0 h ago (1199/1199 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__cl95cd1d0c-3969469 | slw_fe_v1 | postcts_gate_FF | 10.9 | last meaningful line 0.0 h ago (118082/118082 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3170974 | slw_fe_v1 | hat_gate_before_TT | 8.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-4082911 | slw_hc2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 52.5 |  | NO-DATA: no log found |  |
| epyc8 | h1link_E34b_tt | h1link_E34b_tt | sta_link | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1296473-0-check | ot-rb-1296473-0-check | check | 1.6 | last meaningful line 0.1 h ago (16639/16639 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-3060915-0-check | ot-rb-3060915-0-check | check | 0.7 | last meaningful line 0.2 h ago (21125/21125 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v8-2359215 | s2eco-dp_kv3_hgi_v8 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | qsphi_ctl_tt | qsphi_ctl_tt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | seamrev_0f15758789 | seamrev_0f15758789 | check | 0.3 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3266277_short_1d6c916be1 | so_3266277_short_1d6c916be1 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | w3b_bays | w3b_bays | w3b_bays_e8 | 0.2 | last meaningful line 0.0 h ago (62/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-3542208 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 4.7 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-421486 | dsdv_slice_kv512_C__t1 | 5_1_grt | 3.9 | last meaningful line 2.5 h ago (776/1785 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-3655909 | sle_su_c | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2639531 | slw_fe_v1 | tt_setup_repair | 5.5 | repair_TNS best 544354 last 544354 rows 662 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-1646029 | slw_st_a_v2 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1164/1181 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-87132 | slw_st_a_v2 | postcts_gate_FF | 4.1 | last meaningful line 0.1 h ago (924/924 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2637436 | slw_su_c | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (8740/8740 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1265757 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | hgeo_h30_route2 | hgeo_h30_route2 | route2 | 5.3 | last meaningful line 0.4 h ago (433/433 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | hgeo_h31_route2 | hgeo_h31_route2 | route2 | 5.3 | last meaningful line 0.6 h ago (433/433 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | ot-rb-724883-0-check | ot-rb-724883-0-check | check | 0.5 | last meaningful line 0.1 h ago (410747/410747 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1433949-15971 | 1433949 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2952539-13940 | 2952539 | route | 1.9 | last meaningful line 0.2 h ago (662/662 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-437637-18430 | 437637 | via_access.run | 0.8 | last meaningful line 0.7 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-965679-6155 | 965679 | run | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | seamrev_48b943be1a | seamrev_48b943be1a | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-249084 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.5895 last 0.5895 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-glue-1686479 | glue | postcts_gate_TT | 0.2 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-glue-1954633 | glue | 5_2_route | 5.9 | drt_violations best 70011 last 70011 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-3576122 | kv3_pv_v5e | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (405/407 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-1469047 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.0 | last meaningful line 2.0 h ago (53/53 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-1752446 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.7 | last meaningful line 1.3 h ago (76/76 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ot-rb-1952246-0-check | ot-rb-1952246-0-check | check | 0.1 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-2168999-0-check | ot-rb-2168999-0-check | check | 0.0 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2599671-0-check | ot-rb-2599671-0-check | check | 4.3 | last meaningful line 0.2 h ago (402809/402809 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | ot-rb-3097055-0-check | ot-rb-3097055-0-check | check | 2.6 | last meaningful line 0.2 h ago (2538/2538 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | ot-rb-4710-2-check_gaps | ot-rb-4710-2-check_gaps | check_gaps | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1377854-18899 | 1377854 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | otc-1621080-9438 | 1621080 | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1711255-11033 | 1711255 | probe3 | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-4155124-3601 | 4155124 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | otc-756221-27219 | 756221 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t2-2387109 | s2eco-dp_ot_s81sl_leaf__t2 | route | 5.5 | last meaningful line 0.1 h ago (514/514 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | so_706735_short_669da61abd | so_706735_short_669da61abd | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_748677_short_bbef4a64f1 | so_748677_short_bbef4a64f1 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | tiles_runs_sample_rt_tiles_t1_12_a1 | tiles_runs_sample_rt_tiles_t1_12_a1 | drt | 0.3 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-1927944 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.6 | last meaningful line 2.5 h ago (410/1417 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t3-3279019 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.9 | last meaningful line 2.7 h ago (414/1421 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t4-1015830 | dsdv_slice_c1x_C__t4 | selrange | 2.9 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-166467 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t9-3603678 | dsdv_slice_c1x_C__t9 | selrange | 1.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c3x_C__t1-1087980 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 5.1 | overflow best 0.6824 last 0.9783 rows 4 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | dpkit-glue-4093749 | glue | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (6675/6675 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | dpkit-kv3_pv_v3e-1951993 | kv3_pv_v3e | 5_1_grt | 2.4 | last meaningful line 0.3 h ago (402/1413 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-283532 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 5.6 | last meaningful line 2.0 h ago (436/1453 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 67.7 |  | NO-DATA: no log found |  |
| intel3 | kvt_path_kv3_hroot | kvt_path_kv3_hroot | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1326896-0-check | ot-rb-1326896-0-check | check | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-1623136-0-check | ot-rb-1623136-0-check | check | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | ot-rb-1886558-0-check | ot-rb-1886558-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | ot-rb-2085304-0-check | ot-rb-2085304-0-check | check | 4.6 | last meaningful line 0.4 h ago (21216/21216 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel3 | ot-rb-2550620-2-check_digest | ot-rb-2550620-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | ot-rb-536016-0-check | ot-rb-536016-0-check | check | 3.2 | last meaningful line 0.2 h ago (9167/9167 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel3 | otc-1165187-31319 | 1165187 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1607142-10153 | 1607142 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-171307-28186 | 171307 | - | 1.0 |  | NO-DATA: no log found |  |
| intel3 | otc-2000284-8742 | 2000284 | lb_1995_1995 | 2.4 | last meaningful line 2.3 h ago (185/185 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-2057975-5995 | 2057975 | macros_only_3 | 4.6 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-2386038-25376 | 2386038 | deck_pin | 4.4 | last meaningful line 4.3 h ago (1/1 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel3 | otc-2448918-29376 | 2448918 | merged_0 | 2.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-3195898-26832 | 3195898 | - | 4.0 |  | NO-DATA: no log found |  |
| intel3 | otc-3941165-16782 | 3941165 | check | 1.3 | last meaningful line 1.0 h ago (125/125 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | prd-s2eco-dp_phy_bridge__8_12-192964 | s2eco-dp_phy_bridge__8_12 | - | 1.5 |  | NO-DATA: no log found |  |
| intel3 | prd-s2eco-dp_sle_su_l0__cl7a55c676-62165 | s2eco-dp_sle_su_l0 | route | 3.4 | last meaningful line 0.3 h ago (448/448 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | seamrev_1e12398423 | seamrev_1e12398423 | regrid2 | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | seamrev_5d3a68b292 | seamrev_5d3a68b292 | regrid2 | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | so_1633371_ff_43940 | so_1633371_ff_43940 | sta | 2.6 | last meaningful line 0.2 h ago (127172/127172 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | so_1905844_ff_27061 | so_1905844_ff_27061 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_1905844_tt_27061 | so_1905844_tt_27061 | sta | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | so_3488086_ff_11653 | so_3488086_ff_11653 | sta | 1.5 | last meaningful line 0.3 h ago (2610/2610 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | so_3488086_tt_11653 | so_3488086_tt_11653 | sta | 1.5 | last meaningful line 0.3 h ago (2611/2611 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | so_503396_ff_66031 | so_503396_ff_66031 | sta | 0.8 | last meaningful line 0.0 h ago (3044/3044 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | so_503396_tt_66031 | so_503396_tt_66031 | sta | 0.8 | last meaningful line 0.0 h ago (3076/3076 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2824977-29183 | 2824977 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | s81dk_svc_hi_dsdv_svc_rs__t3_bm | s81dk_svc_hi_dsdv_svc_rs__t3_bm | col_h9_r2__t1__clce45cab5__pvb7e88dd2 | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-734028-12948 | 734028 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-796658-575 | 796658 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_340329_short_3dd6c4d1e8 | so_340329_short_3dd6c4d1e8 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81dk_col_h10_r1__t1__cl95b37463__pvf724da2a_bm | s81dk_col_h10_r1__t1 | dry8 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81dk_col_h9_r1__t1__cl49d7a23e__pv1c15776f_bm | s81dk_col_h9_r1__t1 | dry8 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3697553 | s2eco-dp_col_h9_r0_p4__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h10_r0_p1__t1__cl911743eb_abs | s81dk_col_h10_r0_p1__t1 | col_h10_r0_p1__t1__cl911743eb | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r0_p5__t1__pvb22875c0_bm | s81dk_col_h9_r0_p5__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81dk_col_h9_r2__t1__clb8d86cd5__pvb2cd22a7_abs | s81dk_col_h9_r2__t1 | col_h10_r0_p1__t1__cl911743eb | 0.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | s81dk_dsdv_slice_lepe_mu_LP__t2_abs | s81dk_dsdv_slice_lepe_mu_LP__t2_abs | col_h10_r0_p1__t1__cl911743eb | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1464664 | s2eco-dp_col_h9_r1__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-247593-ins | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_col_h10_r0_p1__t1__cl574cc59d__pv67036687_bm | s81dk_col_h10_r0_p1__t1 | col_h10_r0_p1__t1__cl574cc59d__pv67036687 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81dk_svc_hi_dsdv_svc_rs__t2_att_abs | s81dk_svc_hi_dsdv_svc_rs__t2_att_abs | col_h10_r0_p1__t1__cl574cc59d__pv67036687 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1354171 | s2eco-dp_col_h9_r0_p5__t1 | route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_bb_hg_EN_0__1-2258623 | kv3_bb_hg_EN_0__1 | 5_1_grt | 0.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-849254 | ot_s81sl_leaf__t15 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-street_stn__8e43bc66-3857399 | street_stn__8e43bc66 | 3_5_place_dp | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | ot-rb-1130201-0-check | ot-rb-1130201-0-check | check | 8.6 | last meaningful line 0.2 h ago (835635/835635 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-4057070-31438 | 4057070 | route | 6.6 | last meaningful line 0.4 h ago (675/675 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_bb_hg_WS_3__2-2752436 | kv3_bb_hg_WS_3__2 | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-cbf_q01_s2-1533757 | cbf_q01_s2 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_bb_pv_S_3e__pv_S_2e-3078367 | kv3_bb_pv_S_3e__pv_S_2e | 5_1_grt | 0.7 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-525593 | slw_sc_v1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1559021-14847 | 1559021 | route | 10.2 | last meaningful line 0.4 h ago (735/735 lines) | PROGRESS: log still growing |  |
| intel2 | otc-2011100-5870 | 2011100 | route | 10.2 | last meaningful line 0.2 h ago (482/482 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-fe_v1_eco_2a0b1150-2061198 | s2eco-fe_v1_eco_2a0b1150 | route | 10.8 | last meaningful line 0.0 h ago (674/674 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-cbf_q00_s2-1967473 | cbf_q00_s2 | 5_2_route | 13.1 | drt_violations best 432355 last 432355 rows 1 | before-window best 432355, window best 432355 | PROGRESS: drt_violations: active iteration at 397070 < best completed total 432355 (in-ite |  |

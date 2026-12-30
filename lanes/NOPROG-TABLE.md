# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 102, 'NO-DATA': 15, 'KEEP': 4, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 87.7 | last meaningful line 29.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t3-2600842-3338213 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-1229824 | dsdv_slice_c1x_C__t3 | 1_synth | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 1.0 | repair_TNS best 9.46443e+06 last 9.46443e+06 rows 596 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-1647792 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 0.5 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1803312-17747 | 1803312 | v26 | 0.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg-1727341 | kv3_hg | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.2 h ago (581/581 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r889141819-2725878 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (559/559 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r88f4bfb40-2817898 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r8dffc461a-2817509 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2701761 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (559/559 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (580/580 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r838481cd7-2809791 | kv3_hg_v1p3__r838481cd7 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-2191438 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (569/569 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.5434 last 0.5434 rows 25 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 17.4 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | m8w | 9.2 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | inspiring_chatterjee | inspiring_chatterjee | seat_svc_lo_rs_t1 | 0.3 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-1763325 | dsdv_eng_rr_e_hw16 | generate_abstract | 1.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 195.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-135064-1735 | 135064 | deck | 2.2 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3036343-18279 | 3036343 | base | 0.4 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3181672-18178 | 3181672 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3230381-17267 | 3230381 | sim | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3264826-24160 | 3264826 | base | 0.3 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3356436-21343 | 3356436 | rr | 0.2 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3397616-17764 | 3397616 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3640812-5176 | 3640812 | seat_svc_lo_rs_t1 | 0.1 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3659429-28909 | 3659429 | seat_svc_lo_rs_t1 | 0.0 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3717460-7947 | 3717460 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4120594-31682 | 4120594 | deck | 2.4 | last meaningful line 0.5 h ago (76/76 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_2144313_ff_78313 | so_2144313_ff_78313 | sta | 0.9 | last meaningful line 0.0 h ago (75174/75174 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_2144313_tt_78313 | so_2144313_tt_78313 | sta | 0.9 | last meaningful line -0.0 h ago (60613/60613 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_3537407_ff_57046 | so_3537407_ff_57046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3537407_tt_57046 | so_3537407_tt_57046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3654679_ff_5814 | so_3654679_ff_5814 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3654679_tt_5814 | so_3654679_tt_5814 | sta | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3677984_ff_69348 | so_3677984_ff_69348 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3677984_tt_69348 | so_3677984_tt_69348 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | vigorous_pascal | vigorous_pascal | seat_svc_lo_rs_t1 | 0.4 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1044740 | dsdv_slice_c1x_C__t4 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-884190 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 0.3 | repair_TNS best 1.04531e+07 last 1.04531e+07 rows 105 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t29-4103574 | ot_s81sl_leaf__t29 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8293/8293 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 194.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-1134441-9032 | 1134441 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1171470-13458 | 1171470 | base | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1177802-20485 | 1177802 | pads | 0.0 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1208545-21850 | 1208545 | pads | 0.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1215972-3056 | 1215972 | pregrt_ff_hold | 0.0 | repair_TNS best 1.04531e+07 last 1.04531e+07 rows 105 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | otc-1216363-21409 | 1216363 | pregrt_ff_hold | 0.0 | repair_TNS best 1.04531e+07 last 1.04531e+07 rows 105 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | otc-1242653-14586 | 1242653 | clk | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1242654-22654 | 1242654 | clk | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | p_new | 1.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | p_new | 1.3 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1009585_short_100f1462a7 | so_1009585_short_100f1462a7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1039598_short_9210e59d7f | so_1039598_short_9210e59d7f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1080843_pg_40652 | so_1080843_pg_40652 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_1094152_pg_4642 | so_1094152_pg_4642 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_new | 4.0 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | cranky_hertz | cranky_hertz | m8w | 6.3 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | m8w | 6.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-coll_ucie-2426848 | coll_ucie | 5_2_route | 1.4 | drt_violations best 27800 last 27800 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-432479 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-431221 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.6 | overflow best 0.4569 last 0.8538 rows 216 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-gunit__t1-22891 | gunit__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6358 last 0.7878 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-3543235 | kv3_hg | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-181963 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-3915408 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 6_report | 19.4 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-237366 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2744146 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (44861/44861 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-2928070-0-check | ot-rb-2928070-0-check | check | 1.1 | last meaningful line 0.1 h ago (332/332 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3435735-17913 | 3435735 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-3436991-13014 | 3436991 | macros_only_1 | 0.8 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | ir_in | 4.4 | last meaningful line 0.8 h ago (896/896 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_1_grt | 1.3 | repair_Remaining best 261554 last 261554 rows 191 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1503498 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7738 last 0.7936 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t46-1274544 | ot_s81sl_leaf__t46 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1092/1092 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t47-1280098 | ot_s81sl_leaf__t47 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1072/1072 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-486917-0-check | ot-rb-486917-0-check | check | 0.6 | last meaningful line 0.0 h ago (11314/11314 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-746958-0-check | ot-rb-746958-0-check | check | 0.4 | last meaningful line 0.0 h ago (118750/118750 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1026584-30267 | 1026584 | rr | 0.3 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-1042753 | ot_s81sl_leaf__t13 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1076/1076 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t17-950249 | ot_s81sl_leaf__t17 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1097/1097 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-1125791 | ot_s81sl_leaf__t22 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 97.0 |  | NO-DATA: no log found |  |
| epyc9 | nostalgic_booth | nostalgic_booth | seat_svc_lo_t2 | 0.4 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 0.6 | last meaningful line 0.1 h ago (1608/1608 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_1175881_ff_16439 | so_1175881_ff_16439 | sta | 0.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1175881_tt_16439 | so_1175881_tt_16439 | sta | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3243353_ff_71321 | so_3243353_ff_71321 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | so_3243353_tt_71321 | so_3243353_tt_71321 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | so_969676_short_60610883b0 | so_969676_short_60610883b0 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-587807-14886 | 587807 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 8.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.1 | last meaningful line 1.4 h ago (112/112 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 3_3_place_gp | 0.5 | overflow best 0.1847 last 0.189 rows 21 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 22.2 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-1510997 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.2 | repair_Violations best 1030 last 1030 rows 21 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | frosty_mcclintock | frosty_mcclintock | seat_svc_lo_t5 | 0.4 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 195.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 5.7 | last meaningful line 5.5 h ago (9/9 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-1620286 | s2eco-sle_su_l1 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | sharp_varahamihira | sharp_varahamihira | seat_svc_lo_t5 | 0.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1205595-7989 | 1205595 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-router-drt1231-pv61 | router-drt1231-pv61 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 29.2 | last meaningful line 2.2 h ago (147/148 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 35.4 | drt_violations best 813 last 5406 rows 34 | before-window best 820, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 5211) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 6.5 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 11.5 | last meaningful line 11.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.27 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 6.2 | last meaningful line 6.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1411845-29028 | 1411845 | m8w | 6.1 | last meaningful line 6.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |

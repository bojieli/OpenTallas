# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 99, 'NO-DATA': 14, 'KEEP': 3, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 87.9 | last meaningful line 29.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2600842 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:25167 -> 10:9774 | GRT-LABEL: DESIGN-FAIL: overflow 9774 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2342790 | dsdv_slice_c1x_C__t3 | port_bind | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-263747 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 1.2 | repair_TNS best 9.32667e+06 last 9.32667e+06 rows 706 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-2625229 | dsdv_slice_lepw_mus_C__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1089630-5837 | 1089630 | rr | 0.7 | last meaningful line 0.5 h ago (265/265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2148904-15438 | 2148904 | rr | 0.3 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg-1727341 | kv3_hg | 3_1_place_gp_skip_io | 1.4 | overflow best 0.4201 last 0.4201 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1__r889141819-2725878 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (563/563 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r88f4bfb40-2817898 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1__r8dffc461a-2817509 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2701761 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (561/561 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1964566 | kv3_hg_v1p3__r81da466fe | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.2 h ago (585/585 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r838481cd7-2809791 | kv3_hg_v1p3__r838481cd7 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-2019310 | kv3_hg_v1p3__r8c662a835 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.1 h ago (585/585 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-2524641 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (572/572 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-2142570 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p6-1974992 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-2191438 | kv3_hg_v3 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-2097814 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4643 last 0.4643 rows 32 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 17.7 | last meaningful line 3.8 h ago (9/9 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | m8w | 9.4 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 195.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-135064-1735 | 135064 | deck | 2.5 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-3230381-17267 | 3230381 | al | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3397616-17764 | 3397616 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3706726-26403 | 3706726 | deck | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3773316-10254 | 3773316 | obs | 0.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3779705-3538 | 3779705 | rr | 0.2 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3783511-17157 | 3783511 | obs | 0.2 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3814847-20478 | 3814847 | rr | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3841053-32552 | 3841053 | rr | 0.2 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4011016-14033 | 4011016 | pads | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4020859-29770 | 4020859 | pads | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4025930-23755 | 4025930 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4035200-31335 | 4035200 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4081716-4273 | 4081716 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | s81unr-lepw1 | s81unr-lepw1 | route | 0.3 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_2144313_short_be2dddf0f5 | so_2144313_short_be2dddf0f5 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3537407_short_39a9caf867 | so_3537407_short_39a9caf867 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3654679_ff_5814 | so_3654679_ff_5814 | sta | 0.3 | last meaningful line 0.1 h ago (451/451 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3654679_tt_5814 | so_3654679_tt_5814 | sta | 0.3 | last meaningful line 0.1 h ago (467/467 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3677984_ff_69348 | so_3677984_ff_69348 | sta | 0.3 | last meaningful line 0.0 h ago (912/912 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3677984_tt_69348 | so_3677984_tt_69348 | sta | 0.3 | last meaningful line 0.0 h ago (904/904 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1044740 | dsdv_slice_c1x_C__t4 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-1516933 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-884190 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 0.5 | repair_TNS best 1.02328e+07 last 1.02328e+07 rows 256 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t29-4103574 | ot_s81sl_leaf__t29 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8510/8510 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-4103778 | ot_s81sl_leaf__t72 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (362/362 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t8-211133 | ot_s81sl_leaf__t8 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 194.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1134441-9032 | 1134441 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1171470-13458 | 1171470 | base | 0.3 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1242654-22654 | 1242654 | base | 0.3 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1271772-30660 | 1271772 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1291309-27436 | 1291309 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1380106-6829 | 1380106 | base | 0.2 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1428576-13860 | 1428576 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1495561-7095 | 1495561 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1518887-17648 | 1518887 | base | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1579071-15761 | 1579071 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1601792-110 | 1601792 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2667004-11852 | 2667004 | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-3624453-8533 | 3624453 | p_new | 1.6 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3669486-12762 | 3669486 | p_new | 1.6 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_1366373_short_6c7c9ef94e | so_1366373_short_6c7c9ef94e | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_new | 4.2 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | cranky_hertz | cranky_hertz | m8w | 6.6 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | m8w | 7.0 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_ucie-2426848 | coll_ucie | 5_2_route | 1.7 | drt_violations best 2395 last 2395 rows 2 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-432479 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.8 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-431221 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.8 | overflow best 0.1507 last 0.2248 rows 294 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-3543235 | kv3_hg | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (580/580 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-181963 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (559/559 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-3915408 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (567/567 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 6_report | 19.7 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-237366 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2744146 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (51407/51407 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | ot-rb-2928070-0-check | ot-rb-2928070-0-check | check | 1.3 | last meaningful line 0.2 h ago (334/334 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3435735-17913 | 3435735 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3436991-13014 | 3436991 | macros_only_1 | 1.0 | last meaningful line 0.1 h ago (334/334 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 4.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-coll_core-3880388 | coll_core | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (2901/2901 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1503498 | dsdv_slice_lepe_mu_C__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1044612 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2978 last 0.2978 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t45-1573008 | ot_s81sl_leaf__t45 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.2543 last 0.2543 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t46-1274544 | ot_s81sl_leaf__t46 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t47-1280098 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.4 | overflow best 0.6132 last 0.6132 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t62-1566550 | ot_s81sl_leaf__t62 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9134 last 0.9197 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t71-1570553 | ot_s81sl_leaf__t71 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.1991 last 0.1991 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | drcfix-qcm9-1379502-16829 | drcfix-qcm9-1379502 | rr | 0.3 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-746958-0-check | ot-rb-746958-0-check | check | 0.7 | last meaningful line 0.1 h ago (118754/118754 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1026584-30267 | 1026584 | rr | 0.5 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1862273-20007 | 1862273 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-1626348 | ot_s81sl_leaf__t10 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-1579611 | ot_s81sl_leaf__t41 | 1_synth | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1578845 | ot_s81sl_leaf__t53 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1255066 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 97.3 |  | NO-DATA: no log found |  |
| epyc9 | kvfix_kv3_phy | kvfix_kv3_phy | rr | 0.2 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-router-drt1231-pv67 | s2eco-router-drt1231-pv67 | route | 0.9 | last meaningful line 0.1 h ago (1612/1612 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_1326856_short_60610883b0 | so_1326856_short_60610883b0 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3243353_ff_71321 | so_3243353_ff_71321 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3243353_tt_71321 | so_3243353_tt_71321 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 8.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-kv3_pv_v1n-495416 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.4 | last meaningful line 1.5 h ago (113/113 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-sle_ctl__cla4f6f12f-2273950 | sle_ctl | 3_3_place_gp | 0.7 | overflow best 0.0998 last 0.0998 rows 48 | YOUNG: stage 0.7 h < 1 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | abstract_exact | 22.4 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-1510997 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.4 | repair_Violations best 162 last 162 rows 36 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | frosty_mcclintock | frosty_mcclintock | seat_svc_lo_t5 | 0.6 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 195.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 5.0 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | prd-s2eco-sle_su_l1__cl5ea486db-1620286 | s2eco-sle_su_l1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-router-drt1231-pv61 | router-drt1231-pv61 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pv5752c4ff | s81col-one-pv5752c4ff | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-one-pva4376595 | s81col-one-pva4376595 | route | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-gunit__t1-22891 | gunit__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 29.5 | last meaningful line 2.5 h ago (147/148 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 35.6 | drt_violations best 813 last 5406 rows 34 | before-window best 820, window best 813 | PROGRESS: drt_violations: falling inside the active iteration (5406 -> 5211) |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 6.8 | last meaningful line 6.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 11.7 | last meaningful line 11.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 11.52 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1411845-29028 | 1411845 | m8w | 6.4 | last meaningful line 6.3 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |

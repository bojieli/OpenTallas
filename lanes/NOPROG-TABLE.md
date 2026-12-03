# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 16, 'UNSIGNABLE': 2, 'GRT-LABEL': 17, 'YOUNG': 190, 'NO-DATA': 7, 'KEEP': 7, 'PROGRESS': 31}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3554481 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 44.8 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | pregrt_ff_hold | 12.7 | repair_TNS best 70110.3 last 70110.3 rows 1 | before-window best 70110.3, window best 70110.3 | NO-PROGRESS: repair_TNS best 70110.3 vs 70110.3 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 26.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 40.0 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2973450 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 52787.7 last 52787.7 rows 1 | before-window best 52787.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.0 | last meaningful line 9.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 133513 last 133513 rows 1 | before-window best 133513, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2444444 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 2186.47 last 2186.47 rows 1 | before-window best 2186.47, window best 2186.47 | NO-PROGRESS: repair_TNS best 2186.47 vs 2186.47 before window: < 2 % in 2 h | CANCELLED |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 19.4 | drt_violations best 11 last 11 rows 48 | before-window best 11, window best 11 | NO-PROGRESS: drt_violations best 11 vs 11 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 45.0 | last meaningful line 22.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 30.2 | last meaningful line 26.3 h ago (281/1356 lines) | NO-PROGRESS: no new non-iteration log line for 26.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 30.2 | last meaningful line 14.8 h ago (287/1360 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 30.1 | last meaningful line 25.6 h ago (282/1340 lines) | NO-PROGRESS: no new non-iteration log line for 25.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 33.2 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 33.1 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 10.1 | grt rounds 3 overflow 5:4470 -> 10:2126 -> 15:1515 | GRT-LABEL: DESIGN-FAIL: overflow 2126 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 5_1_grt | 11.6 | grt rounds 2 overflow 5:34843 -> 10:19716 | GRT-LABEL: DESIGN-FAIL: overflow 19716 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 20.7 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 16.3 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 16.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: overflow 59929 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:109062 -> 10:8010 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 36.8 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 16.2 | grt rounds 2 overflow 5:43417 -> 10:37524 | GRT-LABEL: DESIGN-FAIL: overflow 37524 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_1_grt | 7.3 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 15.0 | grt rounds 2 overflow 5:74098 -> 10:78758 | GRT-LABEL: DESIGN-FAIL: overflow 78758 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 26.4 | grt rounds 8 overflow 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 -> 40:872 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 14.5 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 16.7 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 16.2 | grt rounds 2 overflow 5:35857 -> 10:36256 | GRT-LABEL: DESIGN-FAIL: overflow 36256 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 10 last 31 rows 12 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 9.5 | last meaningful line 2.3 h ago (1286/2324 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | tt_setup_repair | 1.4 | repair_TNS best 51343.1 last 51343.1 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3749660 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 10.3 | drt_violations best 189239 last 189239 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4633 last 0.4765 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-612044 | kv3_pc | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-259590 | kv3_pc | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573320 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4135428 | kv3_pc_v1 | 3_4_place_resized | 1.9 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | tt_setup_repair | 3.9 | repair_TNS best 2826.38 last 2826.38 rows 224 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3ne-2472067 | kv3_pv_v3ne | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6017 last 0.6017 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 8.9 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 8.9 | repair_Violations best 3729 last 3729 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-229785 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.8 | overflow best 0.3023 last 0.5457 rows 319 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 9.5 | last meaningful line 4.8 h ago (285/1317 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-3112225 | serdes__t4 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4192/4193 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-2978496 | col_h10_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 617054 last 617054 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-3727918 | col_h10_r1__t1 | 2_1_floorplan | 0.0 | last meaningful line -0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3131617 | col_h10_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 8517 last 8517 rows 12 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 17.4 | last meaningful line 3.5 h ago (1290/2337 lines) | YOUNG: evidence 3.8 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 17.0 | last meaningful line 0.0 h ago (1173/1173 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_2_route | 17.5 | last meaningful line 0.2 h ago (1297/1298 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 27358.8 last 27358.8 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 61558.1 last 61558.1 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 11.9 | last meaningful line 0.8 h ago (278/1288 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc13 | dpkit-kv3_hg_v3-2183723 | kv3_hg_v3 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-1546538 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.6474 last 0.6474 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1927706 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.7793 last 0.7793 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-313585 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-789071 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.0994 last 0.0994 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 16.0 | last meaningful line 1.3 h ago (281/1290 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc13 | dpkit-kv3_pv_v3n-1881623 | kv3_pv_v3n | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-1112936 | kv3_pv_v5 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (79/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v7e-1213700 | kv3_pv_v7e | 3_3_place_gp | 1.3 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | pregrt_ff_hold | 3.2 | repair_TNS best 7605.43 last 7605.43 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | abstract_exact | 20.8 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | postcts_gate_TT | 5.8 | last meaningful line 0.0 h ago (899/899 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t17-2299160 | slice_station__t17 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3112/3112 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t46-2101392 | slice_station__t46 | 5_2_route | 0.9 | drt_violations best 3981 last 3981 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | tiles_head_r21_native_tiles_t18_10 | tiles_head_r21_native_tiles_t18_10 | drt | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t18_7 | tiles_head_r21_native_tiles_t18_7 | drt | 0.2 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 19.5 | last meaningful line 3.0 h ago (1285/2331 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 64161.7 last 64161.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_Violations best 46 last 86 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | hat_gate_after_TT | 7.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2957092 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2854595 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2866205 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 31444.8 last 31444.8 rows 47 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 103318 last 103318 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 11861 last 11861 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 1819.69 last 1819.69 rows 379 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-1996503 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 30640.1 last 30640.1 rows 360 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 12.2 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-827175 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.1 last 0.1 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 14.2 | drt_violations best 378080 last 378080 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 6.9 | drt_violations best 69438 last 69438 rows 2 | YOUNG: evidence 6.9 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-1692740 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5641/5641 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t30-3289602 | ot_s81sl_leaf__t30 | pregrt_ff_hold | 0.9 | repair_TNS best 40614.6 last 40614.6 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | generate_abstract | 12.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_2_route | 13.1 | drt_violations best 91043 last 91043 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t12-2985713 | slice_station__t12 | postcts_gate_FF | 1.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cl66b71008-3244659 | slice_station__t24 | 5_1_grt | 0.9 | repair_Remaining best 66737 last 66737 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3121180 | slice_station__t24 | hat_gate_before_FF | 1.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4115/4115 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t28-1886000 | slice_station__t28 | 5_2_route | 2.3 | drt_violations best 15981 last 15981 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4820/4820 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t48-2053808 | slice_station__t48 | 5_2_route | 1.4 | drt_violations best 9072 last 9072 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (4763/4763 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-2277264 | slice_station__t6 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl945bc067-1623543 | slice_station__t7 | 5_2_route | 1.5 | last meaningful line 0.0 h ago (221/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 17.2 | drt_violations best 164122 last 164122 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 16.3 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 18.5 | last meaningful line 0.5 h ago (1305/1306 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 156 last 209 rows 27 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-524957 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.4 | overflow best 0.2995 last 0.4299 rows 440 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (7197/7197 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-743251-22525 | 743251 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_726260_ff_67880 | so_726260_ff_67880 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_726260_tt_67880 | so_726260_tt_67880 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_2_route | 15.3 | last meaningful line 0.4 h ago (282/283 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1475071 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4112 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (892/892 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-289977 | col_h10_r0_p4__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_2_route | 24.3 | drt_violations best 145306 last 145306 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | hat_gate_before_FF | 16.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3292241 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1775461 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4575 last 0.4575 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-2526710 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1603286 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.3 | repair_TNS best 63611.2 last 63611.2 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-3293670 | kv3_hg_v1p3__r81da466fe | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | tt_setup_repair_grt | 4.6 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl141fc26e-1147279 | kv3_hgi_v1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-307518 | kv3_io_cor_v1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4037273 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7501 last 0.7501 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2e-1317317 | kv3_pv_v2e | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6928 last 0.6969 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v6e-874867 | kv3_pv_v6e | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_sys_SD-1666582 | kv3_sys_SD | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-3540034 | serdes__t2 | 3_3_place_gp | 1.1 | overflow best 0.865 last 0.865 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slice_station__t20-2452080 | slice_station__t20 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t23-2119607 | slice_station__t23 | 3_3_place_gp | 0.2 | overflow best 0.2087 last 0.2184 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 18.4 | drt_violations best 149088 last 149088 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.8 | overflow best 0.2983 last 0.4586 rows 642 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (85/85 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.5 | last meaningful line 4.0 h ago (70/70 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.9 | last meaningful line 4.3 h ago (69/69 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.9 | last meaningful line 4.0 h ago (84/84 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.0 | last meaningful line 3.5 h ago (70/70 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | so_2151379_ff_56169 | so_2151379_ff_56169 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | so_2151379_tt_56169 | so_2151379_tt_56169 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | tt_setup_repair | 4.3 | repair_TNS best 4744.77 last 4744.77 rows 111 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-480622 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1585828 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.4103 last 0.4103 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-1906093 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8812 last 0.8812 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2447489 | col_h9_r1__t1 | 3_1_place_gp_skip_io | 0.0 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3277843 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (3551/3583 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1936765 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.395 last 0.395 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 111518 last 111518 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | 5_2_route | 8.2 | drt_violations best 106109 last 106109 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (2318/2468 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 15.3 | last meaningful line 3.8 h ago (292/1302 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 8.3 | drt_violations best 86273 last 86273 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.7 | last meaningful line 3.3 h ago (294/1304 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-82223 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-2302160 | kv3_hub_Eo | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1323623 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 19.4 | last meaningful line 0.5 h ago (286/1292 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc9 | dpkit-kv3_pv_v4e-886400 | kv3_pv_v4e | 3_3_place_gp | 0.8 | overflow best 0.1983 last 0.1983 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-2177387 | kv3_pv_v6n | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 22.1 | last meaningful line 1.0 h ago (278/1287 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 7.3 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | abstract_exact | 16.3 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1213122 | serdes__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9638 last 0.9638 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.2 | overflow best 0.2983 last 0.4836 rows 397 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.4 | last meaningful line 5.3 h ago (81/81 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-4150331 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 5749.9 last 5749.9 rows 110 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3995763 | col_h9_r2__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2359368 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4449 last 0.4449 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-coll_ft__cla4a25d77-4031162 | coll_ft | 5_2_route | 2.9 | drt_violations best 751 last 751 rows 3 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1092788 | kv3_pc_v1 | 2_1_floorplan | 0.5 | repair_Viol best 8516 last 8516 rows 953 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1731481 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8510 last 8510 rows 549 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-964553 | kv3_pc_v1 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v3-1416310 | kv3_pc_v3 | 2_1_floorplan | 0.5 | repair_Viol best 8515 last 8515 rows 474 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 12.8 | last meaningful line 0.1 h ago (282/295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 11.8 | last meaningful line 1.0 h ago (299/1306 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 4_1_cts | 2.9 | last meaningful line 0.3 h ago (5605/5605 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | postcts_gate_FF | 28.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1976422 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.4 | repair_Viol best 4325 last 4325 rows 26 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | eco2-base-496068 | eco2-base | signoff | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | so_3674208_ff_67729 | so_3674208_ff_67729 | signoff | 1.2 |  | NO-DATA: empty log |  |
| intel1 | so_3674208_tt_67729 | so_3674208_tt_67729 | signoff | 1.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-4120743 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.2 h ago (71/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 102961 last 102961 rows 87 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-21374 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 166804 last 166804 rows 80 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 42967.4 last 42967.4 rows 67 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_io_ft-4178007 | kv3_io_ft | 5_2_route | 1.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 19.9 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 30.2 | last meaningful line 4.0 h ago (288/1325 lines) | YOUNG: evidence 4.4 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 27.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | eco2-base-1124675 | eco2-base | - | 1.4 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 23.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_2_route | 9.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-3827430 | col_h9_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | tt_setup_repair | 1.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 42.9 | repair_TNS best 23799.7 last 23799.7 rows 64 | before-window best 24792, window best 23799.7 | PROGRESS: repair_TNS improved 4.0 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2420869 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | 5_1_grt | 4.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-541406 | serdes__t1 | 3_5_place_dp | 1.6 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t3-4098094 | serdes__t3 | 3_5_place_dp | 1.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 14.1 | drt_violations best 6 last 6 rows 49 | before-window best 39, window best 6 | PROGRESS: drt_violations improved 84.6 % in window |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 20.2 | last meaningful line 0.8 h ago (1392/1392 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 16.9 | drt_violations best 523 last 523 rows 25 | before-window best 28130, window best 523 | PROGRESS: drt_violations improved 98.1 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 16.9 | drt_violations best 110 last 110 rows 45 | before-window best 31855, window best 110 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 16.1 | drt_violations best 44 last 44 rows 31 | before-window best 10053, window best 44 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 34.5 | drt_violations best 327 last 640 rows 28 | before-window best 714, window best 327 | PROGRESS: drt_violations improved 54.2 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 37.2 | drt_violations best 1377 last 6049 rows 26 | before-window best 2831, window best 1377 | PROGRESS: drt_violations improved 51.4 % in window |  |
| epyc2 | dpkit-serdes__t15__cla2127225-3939129 | serdes__t15 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t16-4034102 | serdes__t16 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slice_station__t8-2146983 | slice_station__t8 | 5_1_grt | 1.3 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 241 last 250 rows 51 | before-window best 109328, window best 241 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 16.4 | drt_violations best 2668 last 2668 rows 8 | before-window best 239535, window best 2668 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 36.3 | drt_violations best 5 last 5 rows 40 | before-window best 77, window best 5 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 35.9 | drt_violations best 48031 last 48031 rows 4 | before-window best 519889, window best 48031 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1540617 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 26.4 | last meaningful line 1.9 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 19.0 | drt_violations best 3 last 3 rows 17 | before-window best 177323, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-639296 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-896738 | col_h9_r2__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 17.6 | drt_violations best 168 last 168 rows 16 | before-window best 132963, window best 168 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 15.7 | drt_violations best 12459 last 12459 rows 10 | before-window best 43421, window best 12459 | PROGRESS: drt_violations improved 71.3 % in window |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 30.2 | drt_violations best 5033 last 5033 rows 14 | before-window best 47894, window best 5033 | PROGRESS: drt_violations improved 89.5 % in window |  |

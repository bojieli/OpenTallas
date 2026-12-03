# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 18, 'UNSIGNABLE': 1, 'GRT-LABEL': 26, 'YOUNG': 162, 'NO-DATA': 1, 'KEEP': 7, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r0_p1__t1__pv697f40c9-919981 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 94834.6 last 94834.6 rows 1 | before-window best 94834.6, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | pregrt_ff_hold | 9.1 | repair_TNS best 171128 last 171128 rows 1 | before-window best 171128, window best 171128 | NO-PROGRESS: repair_TNS best 171128 vs 171128 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 10.8 | last meaningful line 9.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 43.3 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-597336 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 25.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 9.7 | last meaningful line 8.3 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2540780 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3912090 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3842114 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-4075652 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-951250 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 20.6 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 43.5 | last meaningful line 22.6 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 28.7 | last meaningful line 25.2 h ago (281/1355 lines) | NO-PROGRESS: no new non-iteration log line for 25.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 28.7 | last meaningful line 13.3 h ago (287/1358 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 28.6 | last meaningful line 24.5 h ago (282/1338 lines) | NO-PROGRESS: no new non-iteration log line for 24.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 31.7 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 31.6 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 8.3 | grt rounds 4 overflow 5:53337 -> 10:1071 -> 15:714 -> 20:522 | GRT-LABEL: DESIGN-FAIL: overflow 1071 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | 5_1_grt | 7.7 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 8.2 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 5_1_grt | 10.4 | grt rounds 2 overflow 5:34843 -> 10:19716 | GRT-LABEL: DESIGN-FAIL: overflow 19716 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 19.2 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 14.5 | grt rounds 2 overflow 5:59424 -> 10:37097 | GRT-LABEL: DESIGN-FAIL: overflow 37097 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 14.8 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: overflow 106523 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 14.5 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: overflow 59929 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-4041511 | ot_s81sl_leaf__t34 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:2843 -> 10:2563 | GRT-LABEL: DESIGN-FAIL: overflow 2563 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 20.4 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 10.5 | grt rounds 2 overflow 5:25237 -> 10:24107 | GRT-LABEL: DESIGN-FAIL: overflow 24107 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | 5_1_grt | 12.0 | grt rounds 2 overflow 5:58683 -> 10:42270 | GRT-LABEL: DESIGN-FAIL: overflow 42270 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 35.1 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:43417 -> 10:37524 | GRT-LABEL: DESIGN-FAIL: overflow 37524 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 38.7 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 25.2 | grt rounds 8 overflow 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 -> 40:872 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 13.3 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.5 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_1_grt | 3.4 | grt rounds 2 overflow 5:21930 -> 10:15869 | GRT-LABEL: DESIGN-FAIL: overflow 15869 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:28151 -> 10:22513 | GRT-LABEL: DESIGN-FAIL: overflow 22513 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 10.3 | grt rounds 2 overflow 5:75926 -> 10:40619 | GRT-LABEL: DESIGN-FAIL: overflow 40619 at round 10 > 1000 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 27.2 | grt rounds 2 overflow 5:33584 -> 10:30815 | GRT-LABEL: DESIGN-FAIL: overflow 30815 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 28.7 | grt rounds 5 overflow 5:1843 -> 10:1710 -> 15:1420 -> 20:1225 -> 25:832 | GRT-LABEL: DESIGN-FAIL: overflow 1710 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | abstract_exact | 11.6 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 8.8 | last meaningful line 0.7 h ago (1285/2295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-394158 | col_h10_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1261094 | col_h10_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | tt_setup_repair | 2.0 | repair_TNS best 69277.8 last 69277.8 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-405834 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3749660 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3554481 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-803204 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4565 last 0.4574 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-480087 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-425122 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | repair_Remaining best 82727 last 82727 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 11527.3 last 11527.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-887657 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4661 last 0.4725 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 33848 last 33848 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-915952 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4661 last 0.4701 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-788642 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3445 last 0.3445 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-674562 | col_h9_r2__t1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-561162 | dsdv_slice_lepe_mu_LP__t2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4908 last 0.4908 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | 5_1_grt | 1.5 | last meaningful line 0.4 h ago (268/1299 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-612044 | kv3_pc | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-259590 | kv3_pc | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8172 last 0.8172 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573320 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8519 last 8519 rows 1226 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4135428 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-900315 | kv3_pv_v1e | pregrt_ff_hold | 5.3 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (12391/12391 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | pregrt_ff_hold | 7.6 | repair_TNS best 61685.6 last 61685.6 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-229785 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.5 | overflow best 0.5668 last 0.5668 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-541406 | serdes__t1 | 2_1_floorplan | 0.4 | repair_Viol best 142 last 142 rows 150 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-4098094 | serdes__t3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-3325353 | serdes__t4 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t24__cl66b71008-853203 | slice_station__t24 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t24__cleece78ec-788506 | slice_station__t24 | 3_3_place_gp | 0.3 | overflow best 0.2191 last 0.2191 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-165502-2759 | 165502 | replay | 2.6 | repair_Violations best 93331 last 93331 rows 125 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | postcts_gate_TT | 10.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-400504 | col_h10_r2__t1 | 3_5_place_dp | 0.3 | repair_Violations best 2522 last 2522 rows 14 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 15.9 | last meaningful line 2.0 h ago (1290/2323 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 15.5 | last meaningful line 2.5 h ago (1289/2318 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | postcts_gate_FF | 16.0 | last meaningful line 0.0 h ago (60665/60665 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-127320 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1978 last 0.1978 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | hat_gate_before_FF | 10.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-690331 | kv3_hg_v1p3__r8c662a835 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-248949 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-158405 | kv3_pc | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-313585 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8510 last 8510 rows 1211 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-789071 | kv3_pc_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-264074 | kv3_pv_v12 | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6e-101703 | kv3_pv_v6e | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9271 last 0.9271 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | tt_setup_repair | 1.7 | repair_TNS best 1137.36 last 1137.36 rows 342 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-347944 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (278/1282 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | abstract_exact | 19.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | postcts_gate_FF | 10.0 | last meaningful line 0.0 h ago (60160/60160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 4.3 | repair_TNS best 1.13961e+06 last 1.13961e+06 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t17-463976 | slice_station__t17 | 3_3_place_gp | 0.2 | overflow best 0.2724 last 0.2733 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slice_station__t22-464979 | slice_station__t22 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t19_5 | tiles_head_r21_native_tiles_t19_5 | drt | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t25_24 | tiles_head_r21_native_tiles_t25_24 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | tt_setup_repair | 5.4 | repair_TNS best 769.378 last 769.378 rows 355 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 17.7 | last meaningful line 1.2 h ago (1285/2314 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-593779 | col_h10_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | 5_2_route | 8.3 | drt_violations best 3574 last 3574 rows 16 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3519834 | col_h9_r0_p2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3541663 | col_h9_r0_p2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3559606 | col_h9_r0_p3__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (1287/1289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-2439671 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 30653.5 last 30653.5 rows 344 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2957092 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 26607.2 last 26607.2 rows 471 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2832108 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 27744.9 last 27744.9 rows 337 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-2824493 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3108173 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3523755 | col_h9_r2__t1 | stage_odb_guard | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.3 h ago (1289/1290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | abstract_exact | 11.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | hat_gate_before_FF | 6.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_io_ft-3655580 | kv3_io_ft | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | pregrt_ff_hold | 10.9 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3n-545743 | kv3_pv_v3n | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 12.4 | last meaningful line 0.3 h ago (288/289 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 5.2 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 5_2_route | 11.1 | drt_violations best 104795 last 104795 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_2_route | 11.4 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t28-1886000 | slice_station__t28 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (238/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__clc8fb2c8c-3547348 | slice_station__t40 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t47-3648540 | slice_station__t47 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 15.7 | last meaningful line 0.3 h ago (1298/1299 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_1_grt | 14.8 | last meaningful line 1.2 h ago (1288/2308 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 17.0 | last meaningful line 0.5 h ago (1295/1296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 38940.5 last 38940.5 rows 276 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (2315/3397 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-524957 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.9 | overflow best 0.306 last 0.4693 rows 75 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-serdes__t12-1631847 | serdes__t12 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | tt_setup_repair_grt | 5.8 | last meaningful line 0.2 h ago (38/38 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 5_2_route | 13.5 | drt_violations best 8034 last 8034 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-2988301 | slice_station__t47 | 6_report | 2.0 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 13.5 | last meaningful line 0.5 h ago (277/1283 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 4_1_cts | 1.4 | last meaningful line 0.3 h ago (7106/7106 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3863391 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_2_route | 14.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_2_route | 23.1 | drt_violations best 145306 last 145306 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | 5_2_route | 8.7 | drt_violations best 13429 last 13429 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2973450 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2719950 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 789 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-2904328 | col_h9_r1__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1603286 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 18252 last 18252 rows 351 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 3.0 | repair_TNS best 78812.4 last 78812.4 rows 691 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 17.1 | last meaningful line 0.1 h ago (309/310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 6_report | 17.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.6 | overflow best 0.2983 last 0.4624 rows 308 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 1.9 | repair_Remaining best 349781 last 349781 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1383401 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.2 | last meaningful line 2.8 h ago (70/70 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.6 | last meaningful line 3.0 h ago (69/69 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.6 | last meaningful line 2.8 h ago (84/84 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.8 | last meaningful line 2.3 h ago (70/70 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-2238644-15815 | 2238644 | signoff | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | tt_setup_repair | 4.3 | repair_TNS best 11461.4 last 11461.4 rows 194 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | tt_setup_repair | 5.7 | repair_TNS best 10926.9 last 10926.9 rows 41 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | tt_setup_repair | 4.3 | repair_TNS best 12836.3 last 12836.3 rows 375 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3277843 | col_h9_r1__t1 | hold_gate | 2.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3130816 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.2282 last 0.2282 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2444444 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 2132.29 last 2132.29 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (1278/1279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (1198/1198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 5_1_grt | 16.4 | last meaningful line 4.3 h ago (294/1304 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 13.8 | last meaningful line 2.3 h ago (292/1300 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 14.2 | last meaningful line 1.8 h ago (294/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-1888186 | kv3_hub_Ei | 3_3_place_gp | 0.8 | overflow best 0.3253 last 0.3397 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Eo-2302160 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.7 | overflow best 0.745 last 0.745 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | hat_gate_before_TT | 17.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 14.7 | last meaningful line 0.8 h ago (280/1289 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 5.8 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | abstract_exact | 14.8 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t43-2927372 | slice_station__t43 | 3_3_place_gp | 0.5 | overflow best 0.2135 last 0.2135 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.7 | overflow best 0.663 last 0.663 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.9 | last meaningful line 3.8 h ago (81/81 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | abstract_exact | 14.9 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_2_route | 14.7 | drt_violations best 128244 last 128244 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2842075 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 694 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 102326 last 102326 rows 106 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2916606 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 475 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 58076.1 last 58076.1 rows 322 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 56734.4 last 56734.4 rows 331 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-coll_ft__cla4a25d77-4031162 | coll_ft | 5_2_route | 1.4 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-1132816 | dsdv_slice_lepw_mu_LP__t2 | 3_3_place_gp | 0.9 | overflow best 0.6393 last 0.6393 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | pregrt_ff_hold | 11.3 | repair_TNS best 28304.5 last 28304.5 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (5494/5494 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | abstract_exact | 26.7 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | postcts_gate_TT | 18.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-652293 | col_h10_r2__t1 | 3_4_place_resized | 0.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 26.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | eco2-base-1124675 | eco2-base | - | 0.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 32.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 21.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_2_route | 8.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3172394 | col_h9_r2__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 41.7 | repair_TNS best 25601.7 last 25601.7 rows 64 | before-window best 27443.4, window best 25601.7 | PROGRESS: repair_TNS improved 6.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-304437 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 12.9 | drt_violations best 6 last 6 rows 49 | before-window best 941, window best 6 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-4169897 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 18.7 | last meaningful line 0.1 h ago (1174/1174 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 15.4 | drt_violations best 995 last 995 rows 20 | before-window best 115472, window best 995 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 15.4 | drt_violations best 116 last 116 rows 40 | before-window best 128510, window best 116 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | tt_setup_repair_grt | 4.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 14.6 | drt_violations best 63 last 63 rows 23 | before-window best 29906, window best 63 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 14.9 | drt_violations best 2 last 2 rows 55 | before-window best 7, window best 2 | PROGRESS: drt_violations improved 71.4 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 32.8 | drt_violations best 327 last 2506 rows 26 | before-window best 1038, window best 327 | PROGRESS: drt_violations improved 68.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_1_grt | 6.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 35.4 | drt_violations best 1473 last 1473 rows 24 | before-window best 3040, window best 1473 | PROGRESS: drt_violations improved 51.5 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 14.8 | drt_violations best 268 last 274 rows 28 | before-window best 109328, window best 268 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 14.9 | drt_violations best 48901 last 48901 rows 3 | before-window best 239535, window best 48901 | PROGRESS: drt_violations improved 79.6 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 15.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3292241 | col_h9_r0_p4__t1 | tt_setup_repair | 2.9 | repair_TNS best 0 last 0 rows 40 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 35.0 | drt_violations best 5 last 5 rows 37 | before-window best 77, window best 5 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-480622 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 34.4 | drt_violations best 131226 last 131226 rows 3 | before-window best 519889, window best 131226 | PROGRESS: drt_violations improved 74.8 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 24.9 | last meaningful line 0.4 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 17.5 | drt_violations best 31343 last 31343 rows 3 | before-window best 177323, window best 31343 | PROGRESS: drt_violations improved 82.3 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cld01bb4ae-1230854 | col_h10_r1__t1 | 3_5_place_dp | 0.8 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 16.1 | drt_violations best 3577 last 3577 rows 4 | before-window best 132963, window best 3577 | PROGRESS: drt_violations improved 97.3 % in window |  |
| intel1 | dpkit-ot_s81sl_leaf__t30-1248187 | ot_s81sl_leaf__t30 | 3_5_place_dp | 0.8 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 14.2 | drt_violations best 13302 last 13302 rows 9 | before-window best 109995, window best 13302 | PROGRESS: drt_violations improved 87.9 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 17.9 | drt_violations best 11 last 11 rows 48 | before-window best 36, window best 11 | PROGRESS: drt_violations improved 69.4 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 28.7 | drt_violations best 5076 last 5076 rows 13 | before-window best 252745, window best 5076 | PROGRESS: drt_violations improved 98.0 % in window |  |

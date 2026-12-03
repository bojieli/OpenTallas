# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 20:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 18, 'UNSIGNABLE': 2, 'GRT-LABEL': 28, 'YOUNG': 135, 'NO-DATA': 3, 'KEEP': 4, 'PROGRESS': 35}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 10.0 | last meaningful line 8.8 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 42.5 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 24.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-1451301 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 120562 last 120562 rows 1 | before-window best 120562, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1618734 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 9.0 | last meaningful line 7.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2422422 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2069444 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3303143 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2259519 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 17.1 | grt rounds 2 overflow 5:62916 -> 10:62800 | UNSIGNABLE: GRT overflow flat: overflow 62916 at iteration 5 -> 62800 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | tt_setup_repair_grt | 19.8 | repair_Violations best 0 last 0 rows 49 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -311.29 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 24.2 | last meaningful line 20.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-287466 | col_h10_r0_p4__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 59430.3 last 59430.3 rows 1 | before-window best 59430.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 42.7 | last meaningful line 22.5 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 27.9 | last meaningful line 24.6 h ago (281/1354 lines) | NO-PROGRESS: no new non-iteration log line for 24.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 27.9 | last meaningful line 12.5 h ago (287/1356 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 27.9 | last meaningful line 23.9 h ago (282/1338 lines) | NO-PROGRESS: no new non-iteration log line for 23.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 31.0 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 30.8 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | 5_1_grt | 6.9 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2024373 | ot_s81sl_leaf__t6 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:49242 -> 10:23938 | GRT-LABEL: DESIGN-FAIL: overflow 23938 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 7.5 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 18.5 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 14.0 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: overflow 106523 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 13.7 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: overflow 59929 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-3377258 | ot_s81sl_leaf__t35 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:9098 -> 10:1963 | GRT-LABEL: DESIGN-FAIL: overflow 1963 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 19.9 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 10.0 | grt rounds 2 overflow 5:25237 -> 10:24107 | GRT-LABEL: DESIGN-FAIL: overflow 24107 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | 5_1_grt | 11.5 | grt rounds 2 overflow 5:58683 -> 10:42270 | GRT-LABEL: DESIGN-FAIL: overflow 42270 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 34.6 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 14.0 | grt rounds 2 overflow 5:43417 -> 10:37524 | GRT-LABEL: DESIGN-FAIL: overflow 37524 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_1_grt | 5.0 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 38.0 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 24.4 | grt rounds 7 overflow 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 12.5 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_1_grt | 2.6 | grt rounds 2 overflow 5:21930 -> 10:15869 | GRT-LABEL: DESIGN-FAIL: overflow 15869 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 14.0 | grt rounds 2 overflow 5:37030 -> 10:35364 | GRT-LABEL: DESIGN-FAIL: overflow 35364 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:11919 -> 10:7709 | GRT-LABEL: DESIGN-FAIL: overflow 7709 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_1_grt | 6.0 | grt rounds 2 overflow 5:28151 -> 10:22513 | GRT-LABEL: DESIGN-FAIL: overflow 22513 at round 10 > 1000 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 26.4 | grt rounds 2 overflow 5:33584 -> 10:30815 | GRT-LABEL: DESIGN-FAIL: overflow 30815 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 17.7 | grt rounds 2 overflow 5:33923 -> 10:29543 | GRT-LABEL: DESIGN-FAIL: overflow 29543 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 27.9 | grt rounds 4 overflow 5:1843 -> 10:1710 -> 15:1420 -> 20:1225 | GRT-LABEL: DESIGN-FAIL: overflow 1710 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1261094 | col_h10_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv697f40c9-919981 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 7.5 | last meaningful line 0.3 h ago (1286/2294 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3121476 | col_h9_r0_p6__t1 | 3_3_place_gp | 0.3 | overflow best 0.4438 last 0.4477 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3749660 | col_h9_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3554481 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3181724 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.4575 last 0.4578 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 8.3 | last meaningful line 0.0 h ago (1159/1159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3084288 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.2753 last 0.2753 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-900315 | kv3_pv_v1e | pregrt_ff_hold | 4.6 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | pregrt_ff_hold | 8.3 | repair_TNS best 171128 last 171128 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (11674/11674 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | pregrt_ff_hold | 6.9 | repair_TNS best 61685.6 last 61685.6 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-serdes__t4-3325353 | serdes__t4 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 5_1_grt | 9.6 | last meaningful line 0.2 h ago (310/1315 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-3081696 | slice_station__t38 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-165502-2759 | 165502 | replay | 1.9 | repair_Violations best 111428 last 111428 rows 91 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-2790243-13757 | 2790243 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-col-h9-r0-p3--t1--cl0cd90c0e--pv13474472-dump-3228097 | col-h9-r0-p3--t1--cl0cd90c0e--pv13474472-dump | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | 5_1_grt | 9.7 | repair_Remaining best 191739 last 191739 rows 72 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | 5_1_grt | 10.1 | last meaningful line -0.0 h ago (3505/3522 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 15.2 | last meaningful line 1.2 h ago (1290/2314 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 14.8 | last meaningful line 1.7 h ago (1289/2310 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | hat_gate_after_FF | 15.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-3094254 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line -0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | tt_setup_repair_grt | 9.7 | repair_Violations best 712 last 739 rows 49 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hgi_v7-1226616 | kv3_hgi_v7 | 3_3_place_gp | 1.0 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | 4_1_cts | 0.9 | last meaningful line -0.0 h ago (7274/7274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-347944 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.7 | repair_TNS best 97500.4 last 97500.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 6_report | 18.5 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-4041511 | ot_s81sl_leaf__t34 | pregrt_ff_hold | 2.1 | repair_TNS best 861163 last 861163 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | postcts_gate_TT | 9.3 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | hold_gate | 3.6 | last meaningful line -0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3149108-3517 | 3149108 | gen_lint_check | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3248566-27562 | 3248566 | gen_lint_check | 0.1 | last meaningful line -0.0 h ago (59/59 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 2.8 h ago (70/127 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | tt_setup_repair | 4.9 | repair_TNS best 32117.2 last 32117.2 rows 59 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 17.2 | last meaningful line 0.7 h ago (1285/2306 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-593779 | col_h10_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | 5_2_route | 7.8 | drt_violations best 13429 last 13429 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-2439671 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 122211 last 122211 rows 52 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2957092 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 94027.3 last 94027.3 rows 124 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2832108 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 124450 last 124450 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-2824493 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-597336 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3108173 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 152 last 171 rows 39 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.1 h ago (1283/1284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.1 h ago (1285/1286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | abstract_exact | 10.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (2318/3349 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | pregrt_ff_hold | 10.4 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-545743 | kv3_pv_v3n | 3_3_place_gp | 0.6 | overflow best 0.5992 last 0.5992 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 11.9 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 4.7 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 5_2_route | 10.6 | drt_violations best 104795 last 104795 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_2_route | 10.9 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t28-1886000 | slice_station__t28 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 14.9 | last meaningful line 0.1 h ago (1294/1295 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_1_grt | 14.0 | last meaningful line 0.5 h ago (1288/2295 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 16.2 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-432325 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.5222 last 0.5222 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (3488/3520 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-412296 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.3968 last 0.4199 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | tt_setup_repair_grt | 14.9 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-524957 | ot_s81sl_leaf__t2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.965 last 0.965 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 5_2_route | 12.8 | drt_violations best 78912 last 78912 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-2988301 | slice_station__t47 | 5_2_route | 1.3 | last meaningful line 0.0 h ago (253/254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-375519 | slice_station__t8 | 3_3_place_gp | 0.3 | overflow best 0.3364 last 0.3364 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (7048/7048 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3863391 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2114 last 0.2114 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | postcts_gate_FF | 13.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_2_route | 22.3 | last meaningful line 0.5 h ago (1295/1296 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | 5_2_route | 7.9 | drt_violations best 66078 last 66078 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3292241 | col_h9_r0_p4__t1 | tt_setup_repair | 2.1 | repair_TNS best 82703.2 last 82703.2 rows 75 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2973450 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 2.3 | repair_TNS best 176784 last 176784 rows 195 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1058867 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 1.4 | last meaningful line 0.2 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2987448 | kv3_pv | 3_3_place_gp | 0.6 | overflow best 0.5609 last 0.5609 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 16.4 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_2_route | 16.3 | drt_violations best 11163 last 11163 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.8 | overflow best 0.2983 last 0.531 rows 100 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1129298 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1222628 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1339688 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.3 | overflow best 0.4482 last 0.4491 rows 24 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1383401 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.2 | overflow best 0.5703 last 0.5703 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.5 | last meaningful line 2.0 h ago (70/70 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.9 | last meaningful line 2.3 h ago (69/69 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.9 | last meaningful line 2.0 h ago (84/84 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.0 | last meaningful line 1.5 h ago (70/70 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-2238644-15815 | 2238644 | signoff | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | acl-1577261 | acl | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | acl-3799454 | acl | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8932/8932 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-480622 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | tt_setup_repair | 5.0 | repair_TNS best 41718.4 last 41718.4 rows 290 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | tt_setup_repair | 3.3 | repair_TNS best 6411.52 last 6411.52 rows 162 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | tt_setup_repair | 3.6 | repair_TNS best 106320 last 106320 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2540780 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3277843 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 28180.1 last 28180.1 rows 387 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3912090 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3842114 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-4075652 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-951250 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2444444 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 41951.2 last 41951.2 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | postcts_gate_FF | 6.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 5_1_grt | 15.7 | last meaningful line 3.5 h ago (294/1303 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 13.0 | last meaningful line 1.5 h ago (292/1299 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 13.4 | last meaningful line 1.0 h ago (294/1300 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-1888186 | kv3_hub_Ei | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.2 | last meaningful line 3.0 h ago (81/81 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t14_27 | tiles_head_r21_native_tiles_t14_27 | drt | 0.4 | last meaningful line 0.0 h ago (771/771 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 6_report | 14.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_2_route | 13.9 | drt_violations best 128244 last 128244 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cld01bb4ae-1230854 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3559 last 3559 rows 193 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1163417 | col_h10_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2204 last 2204 rows 989 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 174142 last 174142 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 177827 last 177827 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-1132816 | dsdv_slice_lepw_mu_LP__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | pregrt_ff_hold | 10.6 | repair_TNS best 28304.5 last 28304.5 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | hat_gate_before_TT | 9.5 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t30-1248187 | ot_s81sl_leaf__t30 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (5418/5418 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | abstract_exact | 25.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 25.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 32.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 20.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_2_route | 7.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_2_route | 10.9 | drt_violations best 0 last 0 rows 31 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 8.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 40.9 | repair_TNS best 26758.1 last 26758.1 rows 52 | before-window best 27443.4, window best 26758.1 | PROGRESS: repair_TNS improved 2.5 % in window |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 12.1 | drt_violations best 6 last 6 rows 49 | before-window best 2783, window best 6 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | tt_setup_repair_grt | 13.8 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 17.9 | last meaningful line 0.3 h ago (1166/1166 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 14.7 | drt_violations best 1099 last 1706 rows 19 | before-window best 115472, window best 1099 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 14.6 | drt_violations best 116 last 116 rows 35 | before-window best 128510, window best 116 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 13.8 | drt_violations best 63 last 63 rows 23 | before-window best 109865, window best 63 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 14.1 | drt_violations best 2 last 2 rows 55 | before-window best 183, window best 2 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 32.3 | drt_violations best 327 last 2506 rows 26 | before-window best 1038, window best 327 | PROGRESS: drt_violations improved 68.5 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 34.9 | drt_violations best 1492 last 1492 rows 23 | before-window best 3040, window best 1492 | PROGRESS: drt_violations improved 50.9 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 445 last 445 rows 15 | before-window best 109328, window best 445 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 176 last 177 rows 39 | before-window best 111518, window best 176 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 14.2 | drt_violations best 48901 last 48901 rows 3 | before-window best 239535, window best 48901 | PROGRESS: drt_violations improved 79.6 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 14.6 | last meaningful line 1.5 h ago (2367/3686 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 34.3 | drt_violations best 5 last 5 rows 36 | before-window best 174, window best 5 | PROGRESS: drt_violations improved 97.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1603286 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 33.6 | drt_violations best 184922 last 184922 rows 2 | before-window best 519889, window best 184922 | PROGRESS: drt_violations improved 64.4 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 14.1 | drt_violations best 80 last 80 rows 56 | before-window best 85991, window best 80 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 16.8 | drt_violations best 40338 last 40338 rows 2 | before-window best 177323, window best 40338 | PROGRESS: drt_violations improved 77.3 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_2_route | 14.4 | drt_violations best 4506 last 5159 rows 18 | before-window best 68078, window best 4506 | PROGRESS: drt_violations improved 93.4 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 5_2_route | 15.3 | drt_violations best 176 last 195 rows 24 | before-window best 95109, window best 176 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | dpkit-coll_ft__cla4a25d77-4031162 | coll_ft | 5_1_grt | 0.7 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 15.3 | drt_violations best 21248 last 21248 rows 3 | before-window best 132963, window best 21248 | PROGRESS: drt_violations improved 84.0 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 13.4 | drt_violations best 13894 last 13894 rows 8 | before-window best 109995, window best 13894 | PROGRESS: drt_violations improved 87.4 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 17.2 | drt_violations best 11 last 11 rows 45 | before-window best 316, window best 11 | PROGRESS: drt_violations improved 96.5 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 27.9 | drt_violations best 5598 last 5598 rows 12 | before-window best 252745, window best 5598 | PROGRESS: drt_violations improved 97.8 % in window |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'UNSIGNABLE': 4, 'GRT-LABEL': 21, 'YOUNG': 177, 'NO-DATA': 4, 'KEEP': 7, 'PROGRESS': 32}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1261094 | col_h10_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 276930 last 276930 rows 1 | before-window best 276930, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 42.4 | repair_TNS best 24457.8 last 24457.8 rows 57 | before-window best 24792, window best 24457.8 | NO-PROGRESS: repair_TNS best 24457.8 vs 24792 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-kv3_pv_v1e-900315 | kv3_pv_v1e | pregrt_ff_hold | 6.1 | repair_TNS best 52237.5 last 52237.5 rows 1 | before-window best 52237.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 11.5 | last meaningful line 10.3 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 43.8 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 15.4 | drt_violations best 2 last 2 rows 55 | before-window best 2, window best 2 | NO-PROGRESS: drt_violations best 2 vs 2 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-593779 | col_h10_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 92066.4 last 92066.4 rows 1 | before-window best 92066.4, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-2439671 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 236335 last 236335 rows 1 | before-window best 236335, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-2824493 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 103338 last 103338 rows 1 | before-window best 103338, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3108173 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 3025.38 last 3025.38 rows 1 | before-window best 3025.38, window best 3025.38 | NO-PROGRESS: repair_TNS best 3025.38 vs 3025.38 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 25.9 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 39.5 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 10.5 | last meaningful line 9.0 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2444444 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 72250.3 last 72250.3 rows 1 | before-window best 72250.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 5_1_grt | 17.4 | grt rounds 2 overflow 5:82553 -> 10:81144 | UNSIGNABLE: GRT overflow flat: overflow 82553 at iteration 5 -> 81144 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 18.9 | grt rounds 2 overflow 5:62916 -> 10:62800 | UNSIGNABLE: GRT overflow flat: overflow 62916 at iteration 5 -> 62800 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 44.2 | last meaningful line 22.7 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.7 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 29.4 | last meaningful line 25.7 h ago (281/1356 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 29.4 | last meaningful line 14.0 h ago (287/1359 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 29.4 | last meaningful line 25.1 h ago (282/1339 lines) | NO-PROGRESS: no new non-iteration log line for 25.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 32.5 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 32.3 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 9.6 | grt rounds 3 overflow 5:4470 -> 10:2126 -> 15:1515 | GRT-LABEL: DESIGN-FAIL: overflow 2126 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | 5_1_grt | 8.4 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 9.0 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 5_1_grt | 11.1 | grt rounds 2 overflow 5:34843 -> 10:19716 | GRT-LABEL: DESIGN-FAIL: overflow 19716 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 10.9 | grt rounds 2 overflow 5:22446 -> 10:7196 | GRT-LABEL: DESIGN-FAIL: overflow 7196 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 19.7 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 15.0 | grt rounds 2 overflow 5:59424 -> 10:37097 | GRT-LABEL: DESIGN-FAIL: overflow 37097 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 15.3 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: overflow 106523 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 15.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: overflow 59929 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 35.8 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 15.5 | grt rounds 2 overflow 5:43417 -> 10:37524 | GRT-LABEL: DESIGN-FAIL: overflow 37524 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_1_grt | 6.5 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 25.9 | grt rounds 8 overflow 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 -> 40:872 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 14.0 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 16.2 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_1_grt | 4.1 | grt rounds 2 overflow 5:21930 -> 10:15869 | GRT-LABEL: DESIGN-FAIL: overflow 15869 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 15.7 | grt rounds 2 overflow 5:35857 -> 10:36256 | GRT-LABEL: DESIGN-FAIL: overflow 36256 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 11.0 | grt rounds 2 overflow 5:75926 -> 10:40619 | GRT-LABEL: DESIGN-FAIL: overflow 40619 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 9.0 | last meaningful line 1.8 h ago (1286/2318 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (72/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3749660 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3554481 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2420869 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 9.8 | last meaningful line 0.3 h ago (1297/1298 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | 5_2_route | 7.6 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (1349/1915 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-612044 | kv3_pc | 3_3_place_gp | 1.1 | overflow best 0.2536 last 0.2536 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-259590 | kv3_pc | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573320 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.7698 last 0.7736 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-4135428 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.6636 last 0.6636 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | tt_setup_repair | 3.4 | repair_TNS best 10009.8 last 10009.8 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3ne-2472067 | kv3_pv_v3ne | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | pregrt_ff_hold | 8.4 | repair_Violations best 189 last 189 rows 20 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-229785 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.3 | overflow best 0.303 last 0.5975 rows 178 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-541406 | serdes__t1 | 3_3_place_gp | 1.1 | overflow best 0.7626 last 0.7626 rows 66 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-4098094 | serdes__t3 | 3_3_place_gp | 1.4 | overflow best 0.4778 last 0.4778 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4314/4314 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3881/3881 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2334653-13436 | 2334653 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-col-h9-r0-p3--t1--cl0cd90c0e--pv4cfde03b-dump-1888380 | col-h9-r0-p3--t1--cl0cd90c0e--pv4cfde03b-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-1772987 | col_h9_r0_p1__t1 | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 16.4 | last meaningful line 2.5 h ago (1290/2329 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 16.0 | last meaningful line 0.0 h ago (2327/2327 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_2_route | 16.5 | last meaningful line 0.0 h ago (1281/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r8c662a835-690331 | kv3_hg_v1p3__r8c662a835 | 3_2_place_iop | 0.6 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-248949 | kv3_hg_v1p5 | 3_3_place_gp | 0.8 | overflow best 0.0993 last 0.0993 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_io_cor-1173157 | kv3_io_cor | 3_3_place_gp | 0.3 | overflow best 0.4564 last 0.4564 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-158405 | kv3_pc | 3_3_place_gp | 0.8 | overflow best 0.7563 last 0.7681 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-1546538 | kv3_pc_v1 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-313585 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3574 last 0.3574 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-789071 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1342/1342 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-264074 | kv3_pv_v12 | 3_3_place_gp | 0.8 | overflow best 0.483 last 0.5215 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v3n-1881623 | kv3_pv_v3n | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-1112936 | kv3_pv_v5 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6e-101703 | kv3_pv_v6e | 3_3_place_gp | 0.9 | overflow best 0.0978 last 0.0978 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v7e-1213700 | kv3_pv_v7e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | tt_setup_repair | 2.2 | repair_TNS best 399.11 last 399.11 rows 630 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | abstract_exact | 19.8 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | pregrt_ff_hold | 4.8 | repair_TNS best 1.13961e+06 last 1.13961e+06 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 3_3_place_gp | 0.9 | overflow best 0.578 last 0.578 rows 69 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | tiles_head_r21_native_tiles_t19_24 | tiles_head_r21_native_tiles_t19_24 | drt | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t25_5 | tiles_head_r21_native_tiles_t25_5 | drt | 0.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | tt_setup_repair | 4.9 | repair_TNS best 1785.97 last 1785.97 rows 229 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 18.5 | last meaningful line 2.0 h ago (1285/2323 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pva2e3974f-682246 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4282 last 0.4291 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3519834 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3541663 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3559606 | col_h9_r0_p3__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 6.8 | last meaningful line 0.8 h ago (1287/2296 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | tt_setup_repair | 2.7 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | tt_setup_measure_grt | 6.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2957092 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2832108 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_Violations best 1225 last 1225 rows 13 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2854595 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2866205 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 8.0 | drt_violations best 103318 last 103318 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 62941 last 62941 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (3519/3550 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | tt_setup_repair_grt | 21.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | postcts_gate_TT | 11.2 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-827175 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | pregrt_ff_hold | 11.7 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 13.2 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | hat_gate_after_FF | 12.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 5.9 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_kv_leaf__t5-1692740 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t15__cla2127225-3939129 | serdes__t15 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9317 last 0.9327 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-serdes__t16-4034102 | serdes__t16 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9337 last 0.9364 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 5_2_route | 11.8 | drt_violations best 13501 last 13501 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_2_route | 12.1 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t12-2985713 | slice_station__t12 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t28-1886000 | slice_station__t28 | 5_2_route | 1.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t48-2053808 | slice_station__t48 | hat_gate_before_TT | 0.4 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-2277264 | slice_station__t6 | 3_3_place_gp | 0.3 | overflow best 0.2396 last 0.2396 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slice_station__t7__cl945bc067-1623543 | slice_station__t7 | pregrt_ff_hold | 0.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-slice_station__t8-2146983 | slice_station__t8 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3128/3128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 16.4 | last meaningful line 0.5 h ago (1304/1305 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | postcts_gate_TT | 15.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 17.7 | last meaningful line 0.3 h ago (1301/1302 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 5404.65 last 5404.65 rows 103 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 5_2_route | 10.3 | drt_violations best 10994 last 10994 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_2_route | 6.4 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-524957 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.7 | overflow best 0.2995 last 0.4695 rows 256 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-1631847 | serdes__t12 | 3_4_place_resized | 1.1 | repair_Remaining best 10675 last 10675 rows 296 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 6_report | 14.3 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 14.2 | last meaningful line 1.3 h ago (277/1286 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (7162/7162 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3863391 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.0 | last meaningful line 0.5 h ago (83/83 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | eco2-base-2560380 | eco2-base | signoff | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_2_route | 14.8 | last meaningful line 0.3 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4112 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-289977 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8152 last 0.8152 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_2_route | 23.8 | drt_violations best 145306 last 145306 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | 5_2_route | 9.4 | drt_violations best 3518 last 3518 rows 24 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3292241 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-154296 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4284 last 0.4284 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2973450 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-17821 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.2609 last 0.2609 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-4032503 | col_h9_r1__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1603286 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-129431 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.1985 last 0.1985 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 3.8 | repair_TNS best 63611.2 last 63611.2 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-3293670 | kv3_hg_v1p3__r81da466fe | 3_3_place_gp | 0.7 | overflow best 0.5459 last 0.546 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl141fc26e-1147279 | kv3_hgi_v1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-307518 | kv3_io_cor_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4037273 | kv3_pc_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6e-874867 | kv3_pv_v6e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-3540034 | serdes__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 17.9 | drt_violations best 149088 last 149088 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | abstract_exact | 17.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.3 | overflow best 0.2983 last 0.4909 rows 522 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.3 h ago (85/85 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.0 | last meaningful line 3.5 h ago (70/70 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.4 | last meaningful line 3.8 h ago (69/69 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.4 | last meaningful line 3.5 h ago (84/84 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 4.5 | last meaningful line 3.0 h ago (70/70 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-2238644-15815 | 2238644 | signoff | 2.4 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | acl-560457 | acl | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1033005 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8287 last 0.8374 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-480622 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3277843 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1540617 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (2312/3404 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-733810 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 93524 last 93524 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-691933 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 111518 last 111518 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | hat_gate_before_FF | 5.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 14.8 | last meaningful line 3.3 h ago (292/1302 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 7.8 | drt_violations best 86273 last 86273 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.2 | last meaningful line 2.8 h ago (294/1303 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-82223 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.8 | overflow best 0.2039 last 0.2039 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-1888186 | kv3_hub_Ei | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-2302160 | kv3_hub_Eo | 3_4_place_resized | 1.7 | last meaningful line 0.1 h ago (341/341 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1323623 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-886400 | kv3_pv_v4e | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 21.6 | last meaningful line 0.5 h ago (278/1284 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | abstract_exact | 15.8 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1213122 | serdes__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-490538 | slice_station__t14 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t25-498626 | slice_station__t25 | 3_3_place_gp | 0.6 | overflow best 0.2832 last 0.2832 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.7 | overflow best 0.2983 last 0.4622 rows 264 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.9 | last meaningful line 4.8 h ago (81/81 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-422975 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-310494 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 523 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-99404 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 29362.7 last 29362.7 rows 377 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | tt_setup_repair | 2.7 | repair_TNS best 40204.6 last 40204.6 rows 10 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | tt_setup_repair | 2.7 | repair_TNS best 38361.7 last 38361.7 rows 15 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-coll_ft__cla4a25d77-4031162 | coll_ft | 5_2_route | 2.2 | drt_violations best 11378 last 11378 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 12.1 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (5555/5555 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | hat_gate_after_TT | 27.9 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | eco2-base-496068 | eco2-base | signoff | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | so_3674208_ff_67729 | so_3674208_ff_67729 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel1 | so_3674208_tt_67729 | so_3674208_tt_67729 | signoff | 0.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-4120743 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5121/5121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5109/5109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5121/5121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4661 last 0.4748 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_io_ft-4178007 | kv3_io_ft | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 19.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 29.4 | last meaningful line 3.2 h ago (288/1322 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 27.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | eco2-base-1124675 | eco2-base | - | 0.9 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | abstract_exact | 33.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 22.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_2_route | 9.3 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | 4_1_cts | 0.2 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | tt_setup_repair | 2.7 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t4-3325353 | serdes__t4 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 13.6 | drt_violations best 6 last 6 rows 49 | before-window best 126, window best 6 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.2 | last meaningful line 0.1 h ago (1198/1198 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 15.9 | drt_violations best 820 last 820 rows 22 | before-window best 115472, window best 820 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 15.9 | drt_violations best 116 last 116 rows 42 | before-window best 128510, window best 116 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 15.1 | drt_violations best 56 last 56 rows 26 | before-window best 14494, window best 56 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 33.5 | drt_violations best 327 last 841 rows 27 | before-window best 837, window best 327 | PROGRESS: drt_violations improved 60.9 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-1996503 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 36.2 | drt_violations best 1377 last 1377 rows 25 | before-window best 3040, window best 1377 | PROGRESS: drt_violations improved 54.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 15.6 | drt_violations best 241 last 241 rows 44 | before-window best 109328, window best 241 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 15.7 | drt_violations best 5673 last 5673 rows 5 | before-window best 239535, window best 5673 | PROGRESS: drt_violations improved 97.6 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 16.1 | last meaningful line 0.1 h ago (3837/3863 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 35.8 | drt_violations best 5 last 5 rows 38 | before-window best 77, window best 5 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3984508 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.8 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 35.4 | drt_violations best 131226 last 131226 rows 3 | before-window best 519889, window best 131226 | PROGRESS: drt_violations improved 74.8 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 25.9 | last meaningful line 1.4 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 18.3 | drt_violations best 733 last 733 rows 7 | before-window best 177323, window best 733 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 16.8 | drt_violations best 506 last 506 rows 10 | before-window best 132963, window best 506 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 14.9 | drt_violations best 12459 last 12459 rows 10 | before-window best 109995, window best 12459 | PROGRESS: drt_violations improved 88.7 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 18.7 | drt_violations best 11 last 11 rows 48 | before-window best 14, window best 11 | PROGRESS: drt_violations improved 21.4 % in window |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-21374 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 29.4 | drt_violations best 5076 last 5076 rows 13 | before-window best 65555, window best 5076 | PROGRESS: drt_violations improved 92.3 % in window |  |

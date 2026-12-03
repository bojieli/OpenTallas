# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 02:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'UNSIGNABLE': 4, 'GRT-LABEL': 16, 'YOUNG': 185, 'NO-DATA': 5, 'KEEP': 6, 'PROGRESS': 47}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2420869 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 13.5 | last meaningful line 8.8 h ago (285/1326 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 48.3 | drt_violations best 4 last 4 rows 56 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 7.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-kv_base-1591568 | kv_base | 5_1_grt | 6.7 | grt rounds 2 overflow 5:41929 -> 10:41629 | UNSIGNABLE: GRT overflow flat: overflow 41929 at iteration 5 -> 41629 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 30.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 44.0 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 40.3 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.8 | overflow best 0.2983 last 0.479 rows 1682 | before-window best 0.2983, window best 0.4373 | NO-PROGRESS: overflow best 0.4373 vs 0.2983 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 9.5 | last meaningful line 8.0 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 9.9 | last meaningful line 8.3 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.0 | last meaningful line 7.5 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:42339 -> 10:42247 | UNSIGNABLE: GRT overflow flat: overflow 42339 at iteration 5 -> 42247 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 26.1 | grt rounds 2 overflow 5:42449 -> 10:43191 | UNSIGNABLE: GRT overflow flat: overflow 42449 at iteration 5 -> 43191 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 48.7 | last meaningful line 23.2 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.2 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-21374 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 62759.5 last 62759.5 rows 1 | before-window best 62759.5, window best 62759.5 | NO-PROGRESS: repair_TNS best 62759.5 vs 62759.5 before window: < 2 % in 2 h | CANCELLED |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 33.9 | last meaningful line 7.7 h ago (288/1338 lines) | NO-PROGRESS: no new non-iteration log line for 7.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 33.9 | last meaningful line 29.3 h ago (281/1359 lines) | NO-PROGRESS: no new non-iteration log line for 29.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 33.9 | last meaningful line 18.5 h ago (287/1365 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 33.9 | last meaningful line 28.6 h ago (282/1344 lines) | NO-PROGRESS: no new non-iteration log line for 28.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 37.0 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 36.8 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 13.5 | grt rounds 3 overflow 5:1676 -> 10:1712 -> 15:1432 | GRT-LABEL: DESIGN-FAIL: overflow 1712 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 12.9 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t3-3984514 | serdes__t3 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:5098 -> 10:4304 | GRT-LABEL: DESIGN-FAIL: overflow 4304 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 24.2 | grt rounds 2 overflow 5:14064 -> 10:11756 | GRT-LABEL: DESIGN-FAIL: overflow 11756 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 19.5 | grt rounds 2 overflow 5:48312 -> 10:38653 | GRT-LABEL: DESIGN-FAIL: overflow 38653 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 19.5 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 5_1_grt | 9.3 | grt rounds 2 overflow 5:101838 -> 10:70478 | GRT-LABEL: DESIGN-FAIL: overflow 70478 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 11.5 | grt rounds 4 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 10.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 40.6 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 18.5 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 23.4 | grt rounds 2 overflow 5:70030 -> 10:67668 | GRT-LABEL: DESIGN-FAIL: overflow 67668 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 16.6 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 15.5 | grt rounds 2 overflow 5:61720 -> 10:47203 | GRT-LABEL: DESIGN-FAIL: overflow 47203 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 19.2 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | tt_setup_repair | 4.6 | repair_TNS best 31086.5 last 31086.5 rows 167 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.3 h ago (72/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | tt_setup_repair | 3.1 | repair_TNS best 4279.27 last 4279.27 rows 111 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3331156 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.5 | overflow best 0.4359 last 0.4359 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2943905 | col_h9_r0_p3__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6090/6090 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2877654 | col_h9_r0_p4__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (842/842 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv8995e794-1982231 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2014260 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.1 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | tt_setup_repair | 3.0 | repair_TNS best 680.237 last 680.237 rows 435 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | 5_1_grt | 5.4 | repair_Remaining best 121497 last 121497 rows 73 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-3671791 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.5251 last 0.5251 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-3686616 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.521 last 0.521 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | last meaningful line -0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2845010 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 60774.4 last 60774.4 rows 72 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | 5_2_route | 8.0 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | 5_2_route | 8.3 | drt_violations best 58265 last 58265 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 4.2 | repair_TNS best 9303.98 last 9303.98 rows 3 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 2.8 | repair_Violations best 5012 last 5025 rows 105 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3614102 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8511 last 8511 rows 630 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | pregrt_ff_hold | 7.9 | repair_TNS best 128253 last 128253 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 12.9 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3005439 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.8 | overflow best 0.3138 last 0.477 rows 120 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-683461 | serdes__t15 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4966/4966 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 5_2_route | 5.3 | drt_violations best 25981 last 25981 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 5_2_route | 5.1 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc-65377 | ap-render-dpkit-col_h9_r1__t1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 140008 last 140008 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 16414.3 last 16414.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 20.9 | last meaningful line 0.8 h ago (1289/2307 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 20.5 | last meaningful line 0.5 h ago (2486/2512 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_2_route | 21.0 | drt_violations best 1688 last 1709 rows 19 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 78016.4 last 78016.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | last meaningful line -0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 33848 last 33848 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | postcts_gate_TT | 15.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 9.3 | drt_violations best 19189 last 19189 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 2_4_floorplan_pdn | 5.4 | last meaningful line 0.2 h ago (108/108 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-3508674 | serdes__t3 | 2_1_floorplan | 0.8 | repair_Viol best 142 last 142 rows 49 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-serdes__t4-2862739 | serdes__t4 | 2_3_floorplan_tapcell | 1.1 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | 5_2_route | 4.1 | last meaningful line -0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1592210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-65186-19931 | 65186 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3245025 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 23.2 | last meaningful line 0.3 h ago (1294/1295 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-315699 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.2 h ago (1282/2293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | postcts_gate_TT | 5.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-520430 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.5 h ago (72/84 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-534707 | col_h9_r0_p4__t1 | tt_setup_repair | 2.2 | repair_TNS best 2229.3 last 2229.3 rows 114 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-866011 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 51756.4 last 51756.4 rows 228 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-392561 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 66941.8 last 66941.8 rows 368 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 11.5 | drt_violations best 177978 last 177978 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-694455 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 59796.2 last 59796.2 rows 331 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-417389 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 62170.9 last 62170.9 rows 391 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2854595 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2866205 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | tt_setup_measure_grt | 4.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-944462 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 108625 last 108625 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-413426 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-951937 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 147 last 160 rows 23 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | tt_setup_repair_grt | 5.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (301/1308 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 16.0 | drt_violations best 328017 last 328017 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3178137 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.777 last 0.7781 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clb45db5be-3176837 | serdes__t1 | 3_3_place_gp | 1.1 | overflow best 0.7412 last 0.7412 rows 69 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cl66b71008-3244659 | slice_station__t24 | abstract_exact | 4.7 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_2_route | 4.6 | last meaningful line 0.3 h ago (269/270 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-2277264 | slice_station__t6 | 5_2_route | 5.0 | drt_violations best 16114 last 16114 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t8-2146983 | slice_station__t8 | 5_2_route | 5.1 | drt_violations best 1471 last 1471 rows 3 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 20.0 | drt_violations best 124294 last 124294 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_2_route | 10.9 | drt_violations best 1939 last 1939 rows 4 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 20.0 | last meaningful line 1.8 h ago (285/1294 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_2_route | 18.7 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.3 | last meaningful line 2.8 h ago (72/113 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 106183 last 106183 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1365697 | col_h10_r0_p4__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1224519 | col_h10_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | tt_setup_repair | 3.1 | repair_TNS best 9224.7 last 9224.7 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 20.6 | last meaningful line 0.0 h ago (3894/3900 lines) | YOUNG: evidence 3.9 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-250234 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.3 h ago (72/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3854995 | col_h9_r0_p2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (835/835 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | tt_setup_repair | 4.1 | repair_TNS best 682.671 last 682.671 rows 295 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3848288 | col_h9_r0_p2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (926/926 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-293311 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3147454 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.8 | overflow best 0.5122 last 0.5122 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 28160.7 last 28160.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 27624.9 last 27624.9 rows 249 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 7111.97 last 7111.97 rows 256 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1022488 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 57584 last 57584 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1328759 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-727181 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | hat_gate_before_FF | 8.3 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_2_route | 8.6 | drt_violations best 277329 last 277329 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3745394 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.1 | overflow best 0.2966 last 0.5733 rows 292 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3704568 | ot_s81sl_leaf__t6 | 3_3_place_gp | 2.1 | overflow best 0.2981 last 0.4243 rows 311 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t23-453866 | slice_station__t23 | abstract_exact | 3.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t28-1224478 | slice_station__t28 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | abstract_exact | 22.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.2 | last meaningful line 4.8 h ago (85/85 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3629723 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8426 last 0.8876 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-3838693 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_1361554_ff_90186 | so_1361554_ff_90186 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_1361554_tt_90186 | so_1361554_tt_90186 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3678335 | col_h9_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3712269 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 152 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2753939 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-3749611 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (662/662 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3222255 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9955 last 0.9955 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 2173.68 last 2173.68 rows 211 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3253576 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-851635 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 30052 last 30052 rows 327 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 19442 last 19442 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | 5_2_route | 10.4 | drt_violations best 156 last 218 rows 18 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 6_report | 12.3 | last meaningful line 0.2 h ago (35/35 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (9583/9583 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3387745 | kv3_pc_v1 | 1_synth | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1423816 | kv3_pc_v1 | 3_3_place_gp | 2.0 | overflow best 0.2004 last 0.2004 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2926252 | kv3_pv_v1n | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-3283433 | kv3_pv_v3 | 1_2_yosys | 0.6 | last meaningful line 0.1 h ago (362/362 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (6831/6831 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-3385996 | kv3_pv_v6e | 1_synth | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 11.3 | drt_violations best 13831 last 13831 rows 8 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 12.2 | drt_violations best 260303 last 260303 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-2648167 | serdes__t2 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_1_grt | 3.4 | last meaningful line 0.3 h ago (285/529 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1662/1694 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.2 | overflow best 0.2983 last 0.467 rows 1771 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-967542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2154120 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.7 | last meaningful line 0.3 h ago (73/82 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 70885.8 last 70885.8 rows 173 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-1105872 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 3479 last 3479 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 83126.9 last 83126.9 rows 282 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3772798 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.1 h ago (71/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3828315 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.1 h ago (72/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 118200 last 118200 rows 185 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | tt_setup_repair | 3.7 | repair_TNS best 42970 last 42970 rows 617 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-218611 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 9365 last 9365 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-400537 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 161870 last 161870 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3691040 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 171818 last 171818 rows 55 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1404365 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1879318 | col_h9_r2__t1 | tt_setup_repair | 2.7 | repair_TNS best 44014.7 last 44014.7 rows 697 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 3.8 | repair_TNS best 16135.6 last 16135.6 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 3_3_place_gp | 3.2 | last meaningful line -0.0 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 2_1_floorplan | 0.7 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3531835 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.518 last 0.518 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1092788 | kv3_pc_v1 | 3_5_place_dp | 4.3 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1731481 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 1.3 h ago (79/79 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-964553 | kv3_pc_v1 | 3_5_place_dp | 4.3 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-3410932 | kv3_pv | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | abstract_exact | 21.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | tt_setup_repair_grt | 6.7 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | postcts_gate_FF | 32.4 | last meaningful line 0.1 h ago (1633/1633 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1976422 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | so_759535_ff_50221 | so_759535_ff_50221 | merged_gds_drc | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | so_759535_tt_50221 | so_759535_tt_50221 | merged_gds_drc | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | hat_gate_before_FF | 4.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 23.7 | drt_violations best 593441 last 593441 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | merged_gds_drc | 31.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 26.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-686590 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | 5_1_grt | 5.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-960170 | col_h9_r2__t1 | tt_setup_repair | 2.0 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | 5_1_grt | 4.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 14.1 | last meaningful line 6.0 h ago (1285/2333 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 46.9 | repair_TNS best 18801 last 18801 rows 83 | before-window best 20150.6, window best 18801 | PROGRESS: repair_TNS improved 6.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3472259 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 14.3 | drt_violations best 15227 last 15227 rows 6 | before-window best 189239, window best 15227 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3344736 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | 5_1_grt | 3.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3708754 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | 5_1_grt | 4.9 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_1_grt | 7.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | 5_1_grt | 4.3 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2860583 | col_h9_r2__t1 | 3_5_place_dp | 1.1 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_1_grt | 3.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 23.7 | last meaningful line 0.8 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 20.4 | drt_violations best 480 last 3372 rows 34 | before-window best 1099, window best 480 | PROGRESS: drt_violations improved 56.3 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 20.4 | drt_violations best 76 last 76 rows 56 | before-window best 116, window best 76 | PROGRESS: drt_violations improved 34.5 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 19.6 | drt_violations best 7 last 7 rows 45 | before-window best 95, window best 7 | PROGRESS: drt_violations improved 92.6 % in window |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-559741 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 10.7 | drt_violations best 219 last 219 rows 12 | before-window best 239535, window best 219 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 40.9 | drt_violations best 1377 last 2952 rows 28 | before-window best 1492, window best 1377 | PROGRESS: drt_violations improved 7.7 % in window |  |
| epyc2 | dpkit-serdes__t16-3265053 | serdes__t16 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 20.9 | drt_violations best 33508 last 33508 rows 2 | before-window best 164122, window best 33508 | PROGRESS: drt_violations improved 79.6 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 22.2 | drt_violations best 18632 last 18632 rows 2 | before-window best 121498, window best 18632 | PROGRESS: drt_violations improved 84.7 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 20.2 | drt_violations best 3 last 3 rows 43 | before-window best 48901, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1340825 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3388959 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-serdes__t2-3571862 | serdes__t2 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 39.9 | drt_violations best 23939 last 23939 rows 8 | before-window best 184922, window best 23939 | PROGRESS: drt_violations improved 87.1 % in window |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | tt_setup_repair | 4.0 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 30.4 | last meaningful line 5.9 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 22.8 | drt_violations best 1 last 1 rows 48 | before-window best 40338, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-3940874 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3839941 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 19.4 | drt_violations best 5404 last 5404 rows 13 | before-window best 13894, window best 5404 | PROGRESS: drt_violations improved 61.1 % in window |  |
| intel1 | dpkit-slice_station__t21-3753629 | slice_station__t21 | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 33.9 | drt_violations best 4560 last 4560 rows 16 | before-window best 5598, window best 4560 | PROGRESS: drt_violations improved 18.5 % in window |  |

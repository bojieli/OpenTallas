# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 21, 'UNSIGNABLE': 4, 'GRT-LABEL': 15, 'YOUNG': 176, 'NO-DATA': 3, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 5779.16 last 5779.16 rows 1 | before-window best 5779.16, window best 5779.16 | NO-PROGRESS: repair_TNS best 5779.16 vs 5779.16 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 34.2 | repair_TNS best 40249.4 last 40249.4 rows 11 | before-window best 40949.4, window best 40249.4 | NO-PROGRESS: repair_TNS best 40249.4 vs 40949.4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | pregrt_ff_hold | 7.2 | repair_TNS best 146666 last 146666 rows 1 | before-window best 146666, window best 146666 | NO-PROGRESS: repair_TNS best 146666 vs 146666 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 24.6 | last meaningful line 20.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 35.8 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 11.7 | repair_TNS best 312125 last 312125 rows 1 | before-window best 312125, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-205655 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | pregrt_ff_hold | 11.0 | repair_TNS best 51953.4 last 51953.4 rows 1 | before-window best 51953.4, window best 51953.4 | NO-PROGRESS: repair_TNS best 51953.4 vs 51953.4 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 27.8 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 17.6 | last meaningful line 17.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 6.4 | last meaningful line 6.3 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1885080 | col_h10_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 77863.2 last 77863.2 rows 1 | before-window best 77863.2, window best 77863.2 | NO-PROGRESS: repair_TNS best 77863.2 vs 77863.2 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 27.1 | last meaningful line 6.5 h ago (1291/2337 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | tt_setup_repair | 7.6 | repair_TNS best 17688.3 last 17688.3 rows 452 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -312.64 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 13.3 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 17.7 | last meaningful line 17.3 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | pregrt_ff_hold | 11.2 | repair_TNS best 224446 last 224446 rows 1 | before-window best 224446, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 36.0 | last meaningful line 21.8 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 21.2 | last meaningful line 16.5 h ago (285/1334 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 21.2 | last meaningful line 18.5 h ago (281/1346 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 21.1 | last meaningful line 17.5 h ago (282/1330 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 24.2 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 24.1 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 10.5 | grt rounds 4 overflow 5:3781 -> 10:2022 -> 15:1563 -> 20:759 | GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 8.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 6.5 | grt rounds 2 overflow 5:94677 -> 10:47393 | GRT-LABEL: DESIGN-FAIL: overflow 47393 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 31.2 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 17.7 | grt rounds 6 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-hd_host_e-3979498 | hd_host_e | 5_1_grt | 4.3 | grt rounds 2 overflow 5:141465 -> 10:126542 | GRT-LABEL: DESIGN-FAIL: overflow 126542 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.0 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 12.1 | grt rounds 2 overflow 5:73352 -> 10:48790 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 5_1_grt | 8.4 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:36866 -> 10:35491 | GRT-LABEL: DESIGN-FAIL: overflow 35491 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 10.9 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 10.9 | grt rounds 2 overflow 5:45634 -> 10:30968 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | hat_gate_after_FF | 4.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (283/1288 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.5 h ago (70/83 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3715902 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.6 h ago (70/90 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | 5_2_route | 5.9 | last meaningful line 0.1 h ago (1280/1281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6425/6425 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-4092435 | col_h9_r1__t1 | tt_setup_repair | 1.5 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2092403 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-527081 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1860749 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 9485 last 9485 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4179972 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 187668 last 187668 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 44089 last 44089 rows 55 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 5_2_route | 10.2 | drt_violations best 16383 last 16383 rows 3 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | 5_2_route | 10.2 | drt_violations best 1073 last 1073 rows 4 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_2_route | 9.2 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | hat_gate_before_TT | 7.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | hat_gate_before_FF | 10.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | 4_1_cts | 1.6 | repair_Viol best 1539 last 1539 rows 889 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5635/5635 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.37 last 0.37 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1137972 | serdes__t16 | 3_3_place_gp | 0.8 | overflow best 0.5127 last 0.5127 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-2093003 | serdes__t3 | pregrt_ff_hold | 2.6 | repair_TNS best 4157.04 last 4157.04 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (16108/16108 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_2_route | 9.7 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 5.4 | drt_violations best 70384 last 70384 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2-838480 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.0 | overflow best 0.2697 last 0.2697 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.4 | last meaningful line 2.3 h ago (69/69 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.3 | last meaningful line 1.8 h ago (84/84 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.3 | last meaningful line 2.0 h ago (69/69 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | 5_2_route | 6.3 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 8.5 | last meaningful line 2.7 h ago (1287/2312 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 109604 last 109604 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (3485/3517 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 8.4 | last meaningful line 0.7 h ago (1289/2299 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 8.0 | last meaningful line 0.1 h ago (1213/1226 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_1_grt | 8.5 | last meaningful line 1.3 h ago (1288/2310 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (1176/1176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 98230 last 98230 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (3484/3490 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_2_route | 7.1 | last meaningful line 0.4 h ago (1280/1281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (12067/12067 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | pregrt_ff_hold | 10.9 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (169/169 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | tt_setup_repair | 7.3 | repair_Violations best 109 last 142 rows 63 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | tt_setup_repair | 7.0 | repair_Violations best 1339 last 1339 rows 46 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 11.2 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 7.9 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (293/294 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-2857796 | ot_s81sl_leaf__t35 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (277/1282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | tt_setup_repair | 2.5 | repair_Remaining best 177013 last 177013 rows 106 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 5_2_route | 7.5 | drt_violations best 68762 last 68762 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 7.1 | drt_violations best 109865 last 109865 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 7.4 | drt_violations best 3100 last 3100 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3409488 | col_h10_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 2142.11 last 2142.11 rows 182 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3050576 | col_h9_r0_p2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2078265 | col_h9_r0_p4__t1 | tt_setup_repair | 2.9 | repair_TNS best 4110.03 last 4110.03 rows 485 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1586223 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-338353 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-714508 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1121212 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-341939 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2109111 | col_h9_r1__t1 | tt_setup_repair | 2.9 | last meaningful line 0.0 h ago (1264/1264 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-414639 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1260356 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-162604 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 163165 last 163165 rows 83 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1588913 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1539564 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2078021 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-445287 | col_h9_r2__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 44277.1 last 44277.1 rows 545 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_2_route | 10.5 | drt_violations best 183215 last 183215 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 3.2 | last meaningful line 0.8 h ago (304/1311 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_2_route | 10.9 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (12860/12860 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_2_route | 14.2 | drt_violations best 71640 last 71640 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (6345/6345 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | pregrt_ff_hold | 4.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-266208 | slice_station__t50 | 5_2_route | 5.1 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_1_grt | 8.2 | last meaningful line 0.2 h ago (1177/1177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2841859 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 39841.6 last 39841.6 rows 268 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2874694 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 64675.8 last 64675.8 rows 176 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2866732 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 68410 last 68410 rows 179 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2492000 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 27698.3 last 27698.3 rows 530 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3387682 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 186355 last 186355 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 79800.5 last 79800.5 rows 294 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 98230 last 98230 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_2_route | 7.9 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_2_route | 9.6 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2501438 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2787057 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | pregrt_ff_hold | 7.2 | repair_TNS best 9449.51 last 9449.51 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 7.4 | last meaningful line 0.2 h ago (1144/1144 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | 5_1_grt | 6.0 | last meaningful line 0.3 h ago (293/1008 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | pregrt_ff_hold | 6.0 | repair_Violations best 641716 last 641716 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3183724 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.7 | overflow best 0.2983 last 0.4706 rows 285 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | eco2-base-3149325 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 15.6 | last meaningful line 0.2 h ago (1283/2294 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | merged_gds_drc | 25.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_2_route | 27.5 | drt_violations best 114 last 114 rows 10 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-857774 | col_h10_r1__t1 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (1281/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (3496/3522 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 2517.35 last 2517.35 rows 122 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 7.8 | last meaningful line 0.2 h ago (1178/1178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-254512 | col_h9_r0_p3__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2521445 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3061493 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 1 last 1 rows 39 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | postcts_gate_TT | 7.1 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2361917 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 119531 last 119531 rows 148 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1701729 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 57624.8 last 57624.8 rows 325 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 5.8 | last meaningful line 1.5 h ago (311/1320 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_2_route | 10.7 | drt_violations best 68919 last 68919 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6n-2083427 | kv3_pv_v6n | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | postcts_gate_FF | 10.6 | last meaningful line 0.2 h ago (796/796 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | abstract_exact | 14.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | hat_gate_before_TT | 9.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | postcts_gate_FF | 9.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-363132 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (69/69 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | eco2-base-2975989 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-931846-7737 | 931846 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3033656 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2281978 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 28591.9 last 28591.9 rows 548 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 43997 last 43997 rows 570 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-1952845 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-832956 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4433 last 0.4433 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | tt_setup_repair | 2.3 | last meaningful line 0.0 h ago (1562/1562 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 57841 last 57841 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-489407 | col_h9_r2__t1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1001607 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 9.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (10047/10047 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.9 | last meaningful line 0.2 h ago (11229/11229 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_2_route | 7.1 | drt_violations best 80444 last 80444 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 10.6 | last meaningful line 0.5 h ago (281/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 7.5 | last meaningful line 0.8 h ago (279/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 9.6 | last meaningful line 1.8 h ago (283/1293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 7.6 | drt_violations best 85991 last 85991 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 7.7 | last meaningful line 0.0 h ago (5034/5034 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-2177395 | slw_st_a_v2 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1301443 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.2 | last meaningful line 2.0 h ago (81/81 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t26_5 | tiles_head_r21_native_tiles_t26_5 | drt | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t7_10 | tiles_head_r21_native_tiles_t7_10 | drt | 0.3 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (151/151 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 10.0 | last meaningful line 0.3 h ago (287/288 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | hat_gate_after_TT | 7.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | pregrt_ff_hold | 8.7 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 5_2_route | 8.6 | last meaningful line 0.0 h ago (1269/1269 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 12.6 | last meaningful line 0.1 h ago (9222/9222 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | tt_setup_repair | 7.4 | repair_TNS best 9517.09 last 9517.09 rows 787 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 4_1_cts | 3.8 | last meaningful line 0.2 h ago (8720/8720 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 2.8 | last meaningful line 1.3 h ago (298/1305 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 8.6 | last meaningful line 0.3 h ago (279/280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 6.7 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 19.2 | drt_violations best 66698 last 66698 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 10.4 | drt_violations best 1570 last 1570 rows 5 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 21.2 | drt_violations best 252745 last 252745 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 18.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 24.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 25.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 14.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 19.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 16.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | eco2-base-3080872 | eco2-base | - | 1.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | tt_setup_repair | 1.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 5_2_route | 7.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 11.8 | drt_violations best 81 last 81 rows 51 | before-window best 103269, window best 81 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 25.5 | drt_violations best 1038 last 5547 rows 18 | before-window best 3386, window best 1038 | PROGRESS: drt_violations improved 69.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1119301 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1125229 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | 5_1_grt | 5.0 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 13.1 | drt_violations best 1 last 1 rows 47 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 28.2 | drt_violations best 3040 last 11915 rows 18 | before-window best 7660, window best 3040 | PROGRESS: drt_violations improved 60.3 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 22.2 | drt_violations best 2519 last 2519 rows 24 | before-window best 2887, window best 2519 | PROGRESS: drt_violations improved 12.7 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.3 | repair_Violations best 5996 last 5996 rows 12 | before-window best 90289, window best 5996 | PROGRESS: repair_Violations improved 93.4 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 22.5 | drt_violations best 5 last 5 rows 51 | before-window best 2572, window best 5 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 22.5 | drt_violations best 5 last 5 rows 51 | before-window best 1279, window best 5 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 650 last 1861 rows 18 | before-window best 4580, window best 650 | PROGRESS: drt_violations improved 85.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3362976 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3191141 | col_h9_r1__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3286175 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2138760 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 15.6 | drt_violations best 4 last 4 rows 53 | before-window best 155620, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 19.2 | drt_violations best 1 last 1 rows 48 | before-window best 19060, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 18.9 | drt_violations best 2 last 2 rows 52 | before-window best 39, window best 2 | PROGRESS: drt_violations improved 94.9 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 19.7 | repair_Violations best 0 last 0 rows 58 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 19.2 | drt_violations best 1 last 1 rows 49 | before-window best 23, window best 1 | PROGRESS: drt_violations improved 95.7 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 27.5 | drt_violations best 5 last 5 rows 48 | before-window best 8, window best 5 | PROGRESS: drt_violations improved 37.5 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 21.2 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 21.1 | last meaningful line 0.0 h ago (2185/2185 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 21.2 | last meaningful line 5.8 h ago (287/1339 lines) | PROGRESS: log still growing |  |

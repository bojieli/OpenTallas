# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 20, 'UNSIGNABLE': 2, 'GRT-LABEL': 15, 'NO-DATA': 3, 'YOUNG': 189, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 36}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 23.1 | last meaningful line 19.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 34.3 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 13486.6 last 13486.6 rows 1 | before-window best 13486.6, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-949447 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-807881 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 10.2 | repair_TNS best 312125 last 312125 rows 1 | before-window best 312125, window best 312125 | NO-PROGRESS: repair_TNS best 312125 vs 312125 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 26.3 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 16.1 | last meaningful line 15.5 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 89148.8 last 89148.8 rows 1 | before-window best 89148.8, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 76863.5 last 76863.5 rows 1 | before-window best 76863.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | pregrt_ff_hold | 9.1 | repair_TNS best 146677 last 146677 rows 1 | before-window best 146677, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 11.8 | grt rounds 2 overflow 5:42958 -> 10:42873 | UNSIGNABLE: GRT overflow flat: overflow 42958 at iteration 5 -> 42873 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 16.2 | last meaningful line 15.8 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 59430.3 last 59430.3 rows 1 | before-window best 59430.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 34.2 | last meaningful line 21.6 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 19.7 | last meaningful line 15.0 h ago (285/1332 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 19.7 | last meaningful line 17.0 h ago (281/1344 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 19.6 | last meaningful line 16.0 h ago (282/1328 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 22.7 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 22.6 | last meaningful line 19.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:28151 -> 10:22513 | GRT-LABEL: DESIGN-FAIL: overflow 22513 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:3781 -> 10:2022 | GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:94677 -> 10:47393 | GRT-LABEL: DESIGN-FAIL: overflow 47393 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 29.5 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 15.9 | grt rounds 5 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 17.2 | grt rounds 5 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 -> 25:5720 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:73352 -> 10:48790 | GRT-LABEL: DESIGN-FAIL: overflow 48790 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 5_1_grt | 6.7 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 11.9 | grt rounds 2 overflow 5:36866 -> 10:35491 | GRT-LABEL: DESIGN-FAIL: overflow 35491 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 9.4 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:45634 -> 10:30968 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | ap-ageom-kw-svc-hi-dsdv-svc-rs--t2-att-dump-4155161 | svc-hi-dsdv-svc-rs--t2-att-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | tt_setup_repair_grt | 2.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3715902 | col_h10_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 4810 last 4810 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3861638 | col_h9_r1__t1 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-4092435 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-527081 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 43368.8 last 43368.8 rows 580 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3971369 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4262 last 0.4262 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 112713 last 112713 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 59896 last 59896 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 5.8 | repair_Remaining best 298418 last 298418 rows 60 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | postplace_setup | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | pregrt_ff_hold | 5.7 | repair_TNS best 146666 last 146666 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2008404 | kv3_pv_v5ne | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-3400052 | kv3_pv_v8e | 3_3_place_gp | 0.4 | overflow best 0.6278 last 0.6278 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2175482 | ot_s81sl_leaf__t6 | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (280/1285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (16016/16016 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | postcts_gate_FF | 8.2 | last meaningful line 0.0 h ago (2181/2181 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | generate_abstract | 7.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.9 | last meaningful line 0.8 h ago (69/69 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (84/84 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.8 | last meaningful line 0.5 h ago (69/69 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | hat_gate_after_TT | 4.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 7.0 | last meaningful line 1.2 h ago (1287/2301 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 19803.3 last 19803.3 rows 274 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (2328/3455 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-1476462 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-170918 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.3959 last 0.3959 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (3414/3489 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (1276/1277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (11927/11927 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | pregrt_ff_hold | 9.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | pregrt_ff_hold | 5.5 | repair_TNS best 50460.2 last 50460.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | tt_setup_repair | 5.8 | repair_TNS best 2.22 last 2.22 rows 576 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | tt_setup_repair | 5.5 | repair_TNS best 407.818 last 407.818 rows 559 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 9.7 | last meaningful line 1.5 h ago (336/336 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (278/278 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 10.3 | drt_violations best 81 last 81 rows 49 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-2857796 | ot_s81sl_leaf__t35 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6505/6505 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1431883 | ot_s81sl_leaf__t70 | 3_4_place_resized | 2.0 | repair_Remaining best 195150 last 195150 rows 29 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t16-2653662 | serdes__t16 | 3_3_place_gp | 1.3 | overflow best 0.8082 last 0.8082 rows 63 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 5_2_route | 6.0 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 5.6 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 5.9 | drt_violations best 132973 last 132973 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | abstract_exact | 10.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 5_2_route | 9.8 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3409488 | col_h10_r1__t1 | pregrt_ff_hold | 4.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2078265 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (72/84 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-338353 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 10906.8 last 10906.8 rows 59 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 6_report | 24.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-714508 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-341939 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24096.9 last 24096.9 rows 538 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-414639 | col_h9_r1__t1 | pregrt_ff_hold | 2.3 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1260356 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 13431.8 last 13431.8 rows 187 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-162604 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-205655 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1539564 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 16816.6 last 16816.6 rows 155 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-445287 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 166 last 166 rows 17 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 1 last 1 rows 47 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | abstract_exact | 11.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-597313 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | tt_setup_repair | 1.7 | repair_Viol best 70 last 70 rows 79 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_2_route | 9.4 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | hat_gate_before_TT | 15.8 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (12714/12714 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v1n-350253 | kv3_pv_v1n | 3_4_place_resized | 2.4 | last meaningful line 0.2 h ago (609/609 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 11.7 | last meaningful line 0.5 h ago (310/1316 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | pregrt_ff_hold | 9.5 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 3.7 | last meaningful line 0.5 h ago (287/1295 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | pregrt_ff_hold | 3.3 | repair_TNS best 47015.1 last 47015.1 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_2_route | 12.7 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (6046/6046 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (9772/9772 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t50__cl39451317-266208 | slice_station__t50 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | tt_setup_repair | 5.4 | repair_TNS best 39.763 last 39.763 rows 60 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (1288/2302 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3428553 | col_h9_r1__t1 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2492000 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3387682 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3320329 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4235 last 0.4235 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 98230 last 98230 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | hat_gate_before_FF | 5.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | hold_after_tt | 6.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | postcts_gate_TT | 8.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2501438 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 184022 last 184022 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 6.6 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | tt_setup_repair | 5.7 | repair_TNS best 3857.44 last 3857.44 rows 1030 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (2842/2842 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | pregrt_ff_hold | 4.5 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (5628/5628 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3183724 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.2 | overflow best 0.663 last 0.663 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | eco2-base-3149325 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 13.8 | last meaningful line 2.0 h ago (2335/3493 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 23.3 | drt_violations best 282 last 282 rows 7 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_2_route | 25.8 | drt_violations best 152462 last 152462 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (2317/2389 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-639192 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4568 last 0.4581 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-519804 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.4255 last 0.4259 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 9.9 | drt_violations best 22843 last 22843 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | hat_gate_before_FF | 6.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (1279/2291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_2_route | 9.7 | drt_violations best 57841 last 57841 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_e-3979498 | hd_host_e | 5_1_grt | 2.5 | last meaningful line 1.0 h ago (259/1269 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 4.0 | grt_overflow best 15 last 15 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.2 | last meaningful line 1.8 h ago (318/1327 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_2_route | 8.9 | drt_violations best 193959 last 193959 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | pregrt_ff_hold | 6.4 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | postcts_gate_TT | 8.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_2_route | 12.6 | drt_violations best 79809 last 79809 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 5_2_route | 8.8 | drt_violations best 60946 last 60946 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_1_grt | 7.8 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-4150834 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.4 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-25796 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9772 last 0.9772 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7473 last 0.7473 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 4.6 | last meaningful line 4.5 h ago (4/4 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | acl-3304411 | acl | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1885080 | col_h10_r1__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1941185 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 1.0 h ago (70/101 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 25.6 | last meaningful line 0.0 h ago (1291/1291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3033656 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (785/785 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2281978 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-1952845 | col_h9_r1__t1 | tt_setup_repair | 1.2 | repair_TNS best 81360.6 last 81360.6 rows 149 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 4_1_cts | 7.7 | last meaningful line 0.0 h ago (8175/8176 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.2 h ago (9924/9924 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.2 h ago (11056/11056 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (7824/7824 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_2_route | 5.6 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | pregrt_ff_hold | 6.0 | repair_TNS best 94797.9 last 94797.9 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 8.1 | last meaningful line 0.3 h ago (283/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 6.1 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-2177395 | slw_st_a_v2 | postcts_gate_TT | 1.0 | last meaningful line 0.0 h ago (38077/38077 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1301443 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.7 | last meaningful line 0.5 h ago (81/81 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t13_12 | tiles_head_r21_native_tiles_t13_12 | drt | 0.1 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t13_19 | tiles_head_r21_native_tiles_t13_19 | drt | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | postcts_gate_FF | 5.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 8.3 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | hat_gate_before_FF | 5.4 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | tt_setup_repair | 7.0 | repair_TNS best 16715.4 last 16715.4 rows 90 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | pregrt_ff_hold | 8.4 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 5_1_grt | 6.8 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 10.8 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | pregrt_ff_hold | 13.5 | repair_TNS best 126346 last 126346 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | tt_setup_repair | 5.6 | repair_TNS best 10832.2 last 10832.2 rows 331 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (8528/8528 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | postcts_gate_TT | 6.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 4.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 17.4 | last meaningful line 0.3 h ago (302/303 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 8.7 | drt_violations best 129926 last 129926 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_2_route | 9.4 | drt_violations best 291087 last 291087 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 19.7 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 19.7 | last meaningful line 5.0 h ago (283/1326 lines) | YOUNG: evidence 5.6 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 19.6 | last meaningful line 4.5 h ago (284/1324 lines) | YOUNG: evidence 4.9 h < 6 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 19.7 | last meaningful line 4.3 h ago (287/1333 lines) | YOUNG: evidence 4.8 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 17.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 23.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 24.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 18.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 14.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | eco2-base-3080872 | eco2-base | - | 0.3 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 5_2_route | 6.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_1_grt | 2.6 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 32.7 | repair_TNS best 43710.6 last 43710.6 rows 9 | before-window best 45061.6, window best 43710.6 | PROGRESS: repair_TNS improved 3.0 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 15.1 | drt_violations best 92526 last 92526 rows 6 | before-window best 332300, window best 92526 | PROGRESS: drt_violations improved 72.2 % in window |  |
| epyc10 | dpkit-serdes__t3-2093003 | serdes__t3 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 24.0 | drt_violations best 1038 last 5547 rows 18 | before-window best 5978, window best 1038 | PROGRESS: drt_violations improved 82.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2109111 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2078021 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 26.7 | drt_violations best 3040 last 3040 rows 17 | before-window best 9232, window best 3040 | PROGRESS: drt_violations improved 67.1 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 20.7 | drt_violations best 2519 last 2519 rows 23 | before-window best 2887, window best 2519 | PROGRESS: drt_violations improved 12.7 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2841859 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-3140165 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2874694 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2866732 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2787057 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 21.0 | drt_violations best 5 last 5 rows 49 | before-window best 18516, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 18.3 | drt_violations best 1 last 1 rows 54 | before-window best 32, window best 1 | PROGRESS: drt_violations improved 96.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 21.0 | drt_violations best 5 last 5 rows 51 | before-window best 6251, window best 5 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 20.0 | drt_violations best 1 last 1 rows 51 | before-window best 534, window best 1 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 25.8 | drt_violations best 1133 last 1133 rows 16 | before-window best 8542, window best 1133 | PROGRESS: drt_violations improved 86.7 % in window |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_1_grt | 7.9 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3098573 | col_h10_r2__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 29 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | 5_1_grt | 9.1 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 14.1 | drt_violations best 19719 last 19719 rows 2 | before-window best 155620, window best 19719 | PROGRESS: drt_violations improved 87.3 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_1_grt | 5.9 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 17.4 | drt_violations best 1 last 1 rows 48 | before-window best 95085, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 17.1 | drt_violations best 4 last 4 rows 46 | before-window best 404, window best 4 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 17.9 | repair_Violations best 0 last 0 rows 58 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 17.4 | drt_violations best 1 last 1 rows 49 | before-window best 26029, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 26.0 | drt_violations best 5 last 5 rows 48 | before-window best 27, window best 5 | PROGRESS: drt_violations improved 81.5 % in window |  |

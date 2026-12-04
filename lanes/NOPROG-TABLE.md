# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 22, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 9, 'YOUNG': 226, 'NO-DATA': 26, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 35}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 103338 last 103338 rows 1 | before-window best 103338, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 62759.5 last 62759.5 rows 1 | before-window best 62759.5, window best 62759.5 | NO-PROGRESS: repair_TNS best 62759.5 vs 62759.5 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 12.8 | last meaningful line 9.5 h ago (284/1324 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 47.1 | last meaningful line 20.3 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 67335.7 last 67335.7 rows 1 | before-window best 67335.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 60.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 83766.2 last 83766.2 rows 1 | before-window best 83766.2, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 57.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 16414.3 last 16414.3 rows 1 | before-window best 16414.3, window best 16414.3 | NO-PROGRESS: repair_TNS best 16414.3 vs 16414.3 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 81233.5 last 81233.5 rows 1 | before-window best 81233.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 162002 last 162002 rows 1 | before-window best 162002, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:42023 -> 10:42024 | UNSIGNABLE: GRT overflow flat: overflow 42023 at iteration 5 -> 42024 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 47.2 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 9.3 | repair_TNS best 14039.7 last 14039.7 rows 1 | before-window best 14039.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 5805.94 last 5805.94 rows 1 | before-window best 5805.94, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | pregrt_ff_hold | 6.6 | repair_TNS best 18359.6 last 18359.6 rows 1 | before-window best 18359.6, window best 18359.6 | NO-PROGRESS: repair_TNS best 18359.6 vs 18359.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 242536 last 242536 rows 1 | before-window best 242536, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 50.7 | drt_violations best 4307 last 7121 rows 21 | before-window best 4307, window best 7121 | NO-PROGRESS: drt_violations best 7121 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 50.7 | last meaningful line 23.8 h ago (288/1367 lines) | NO-PROGRESS: no new non-iteration log line for 23.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 50.7 | last meaningful line 42.7 h ago (281/1368 lines) | NO-PROGRESS: no new non-iteration log line for 42.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 50.6 | last meaningful line 41.9 h ago (282/1356 lines) | NO-PROGRESS: no new non-iteration log line for 41.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 53.7 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 53.6 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 28.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 16.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 18.9 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 12.4 | grt rounds 4 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 7.3 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 9.3 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_2_route | 9.7 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (1287/2291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 1332.39 last 1332.39 rows 160 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.5 h ago (72/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 18433.3 last 18433.3 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 88146.8 last 88146.8 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (1176/1176 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 43211.5 last 43211.5 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 182970 last 182970 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 88159 last 88159 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 160981 last 160981 rows 88 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 35666.6 last 35666.6 rows 81 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 5406.78 last 5406.78 rows 57 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 2.1 | last meaningful line 0.7 h ago (301/1308 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_2_route | 10.4 | last meaningful line 0.3 h ago (285/286 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | tt_setup_repair | 2.0 | repair_Violations best 880 last 880 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6333/6333 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (9162/9162 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8129/8129 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 4.7 | last meaningful line 0.2 h ago (6346/6346 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 6.0 | drt_violations best 98913 last 98913 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | tt_setup_repair | 4.8 | repair_TNS best 26233.3 last 26233.3 rows 324 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | postcts_gate_TT | 10.0 | last meaningful line 0.0 h ago (97578/97578 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-715450 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.7 | repair_Viol best 4033 last 4033 rows 358 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | drt0255-build-86328 | drt0255-build | cmake_build | 1.1 | last meaningful line 0.0 h ago (21209/21209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | eco2-base-1404245 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1505572-29615 | 1505572 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1622919-29522 | 1622919 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_2_route | 8.6 | drt_violations best 72155 last 72155 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 11.7 | repair_Remaining best 62328 last 62328 rows 226 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 8.9 | repair_Remaining best 225049 last 225049 rows 55 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 51403.8 last 51403.8 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 118588 last 118588 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 170804 last 170804 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (299/1308 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 14.1 | drt_violations best 221526 last 221526 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 8.9 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 4.3 | repair_Remaining best 374137 last 374137 rows 107 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 7.2 | drt_violations best 86 last 86 rows 18 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | generate_abstract | 9.2 | last meaningful line 0.4 h ago (70/70 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1127415-30225 | 1127415 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1543250-16878 | 1543250 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1618617-25961 | 1618617 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1700661-27417 | 1700661 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1722495-17399 | 1722495 | 0e97085609a0 | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1727525-31285 | 1727525 | 0e97085609a0 | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3711829-23487 | 3711829 | merged_26 | 1.6 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-921694-554 | 921694 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-956819-32577 | 956819 | openroad | 0.6 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-957166-9620 | 957166 | openroad | 0.6 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-957381-23463 | 957381 | openroad | 0.6 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-957512-19781 | 957512 | openroad | 0.6 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_1519869_ff_99706 | so_1519869_ff_99706 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1519869_tt_99706 | so_1519869_tt_99706 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_936238_pg_52773 | so_936238_pg_52773 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3305753 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.9 | overflow best 0.3708 last 0.3708 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_1_cts | 0.8 | repair_Viol best 858 last 858 rows 657 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv5b623e07-3733063 | col_h10_r0_p4__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4089/4089 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 11.0 | last meaningful line 1.3 h ago (1287/2337 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 11.0 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 164 last 187 rows 32 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (58/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6403/6403 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-2862536 | kv3_pc | 3_3_place_gp | 1.0 | overflow best 0.6569 last 0.6569 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.586 last 0.586 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3069122 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.2567 last 0.2567 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 11.4 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v4n-3318549 | kv3_pv_v4n | 3_3_place_gp | 0.9 | overflow best 0.2292 last 0.2292 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v5ne-2668938 | kv3_pv_v5ne | 3_3_place_gp | 1.1 | overflow best 0.0983 last 0.0983 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | drt0255-A-4089363 | drt0255-A | eco2 | 0.7 | last meaningful line 0.1 h ago (1248/1248 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | drt0255-C-4114146 | drt0255-C | eco2 | 0.7 | last meaningful line 0.0 h ago (1242/1242 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dtrial-psm-4177010 | dtrial-psm | driver | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 0.7 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-1488874-15130 | 1488874 | ca6a1f88184c | 0.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1774154-13179 | 1774154 | ca6a1f88184c | 0.1 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1874066-1239 | 1874066 | ca6a1f88184c | 0.0 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1874083-24074 | 1874083 | ca6a1f88184c | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1889032-12548 | 1889032 | ca6a1f88184c | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1892442-6479 | 1892442 | ca6a1f88184c | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1898121-32511 | 1898121 | ca6a1f88184c | 0.0 | last meaningful line -0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3567229-4509 | 3567229 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | otc-3820985-1012 | 3820985 | ca6a1f88184c | 0.8 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-47256-2446 | 47256 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.5 h ago (196/196 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | so_1838164_ff_56935 | so_1838164_ff_56935 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | so_1838164_tt_56935 | so_1838164_tt_56935 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-418531 | cbf_q00 | 2_1_floorplan | 0.2 | repair_Viol best 6148 last 6148 rows 707 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-293299 | cbn_q00 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.817 last 0.8563 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-457359 | cbn_q00 | 2_1_floorplan | 0.2 | repair_Viol best 6754 last 6754 rows 526 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q11__cl5cc92dfe-2463454 | cbn_q11 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6150/6150 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1368/1368 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line -0.0 h ago (6576/6576 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-423294 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4631 last 0.4699 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-417789 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4695 last 0.4695 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-458839 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5199 last 0.5199 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-400853 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4633 last 0.4713 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | selrange | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-467258 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5133 last 0.5133 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-619826 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1162 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_host_e-327975 | hd_host_e | tt_setup_repair | 0.3 | repair_TNS best 32563.6 last 32563.6 rows 37 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6523/6523 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-3264086 | kv3_hg_v1p5 | 3_3_place_gp | 1.0 | overflow best 0.4102 last 0.4102 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v3-2311875 | kv3_hg_v3 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (9246/9246 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.9402 last 0.9402 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2437025 | serdes__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.843 last 0.843 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2450715 | sle_ctl | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7617 last 0.7617 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.4 | overflow best 0.2983 last 0.3171 rows 57 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2387022 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.4 | repair_Viol best 4112 last 4112 rows 289 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | eco2-base-4188648 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-703818-24145 | 703818 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2103888_pg_16827 | so_2103888_pg_16827 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2103948_pg_29612 | so_2103948_pg_29612 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2365441 | cbn_q01 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (8652/8652 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-991834 | cbx_q10 | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (5196/5196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4033116 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.7 | repair_Viol best 3306 last 3306 rows 1214 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-3232032 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6741 last 0.6741 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 86 last 86 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 203 last 203 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.5889 last 0.5889 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (712/712 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2312047 | col_h9_r1__t1 | 3_3_place_gp | 1.2 | overflow best 0.225 last 0.225 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3997999 | col_h9_r1__t1 | 3_3_place_gp | 0.7 | overflow best 0.4567 last 0.4584 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-4130269 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4565 last 0.4582 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-2310928 | col_h9_r1__t1 | 3_3_place_gp | 1.2 | overflow best 0.2282 last 0.2282 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (71/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5080/5080 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 285 last 285 rows 7 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 15434 last 15434 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (1284/2295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 168 last 168 rows 16 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 11.4 | drt_violations best 169 last 169 rows 15 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | postplace_setup | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7541/7542 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (8946/8946 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | 4_1_cts | 1.3 | last meaningful line 0.3 h ago (7399/7399 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7898/7899 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | tt_setup_repair | 2.7 | repair_TNS best 73616.7 last 73616.7 rows 121 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v3-1250214 | kv3_hg_v3 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3900937 | kv3_pc | 2_1_floorplan | 0.7 | repair_Viol best 7561 last 7561 rows 1110 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 2_1_floorplan | 0.7 | repair_Viol best 8513 last 8513 rows 455 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 2_1_floorplan | 0.8 | repair_Viol best 8514 last 8514 rows 488 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2834715 | kv3_pv_v1e | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8055 last 0.8055 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 14.4 | last meaningful line 1.3 h ago (310/1319 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | hat_gate_after_FF | 9.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-2467380 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 5.4 | overflow best 0.2991 last 0.4978 rows 1053 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 8.8 | last meaningful line 0.1 h ago (1297/1945 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2247080 | sle_hc0 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_1_grt | 8.5 | last meaningful line 0.5 h ago (292/998 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 8.7 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5757/5757 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | postcts_gate_TT | 8.6 | last meaningful line 0.1 h ago (1708/1708 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-2265617 | sle_su_c | 3_1_place_gp_skip_io | 1.2 | overflow best 0.9301 last 0.9301 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | tt_setup_repair | 9.2 | repair_Violations best 4278 last 4278 rows 22 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 1.2 | overflow best 0.8147 last 0.8147 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9539 last 0.9539 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1573974-15416 | 1573974 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-258693-1761 | 258693 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-4184428 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 1211 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-2658749 | col_h9_r0_p4__t1 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5999/5999 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-3528635 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 48 last 48 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3526323 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 493 last 493 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.1 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | hat_gate_after_TT | 6.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-225981 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 846 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 9.1 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | pregrt_ff_hold | 1.2 | repair_Violations best 88 last 88 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 20.4 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_3_place_gp | 2.8 | overflow best 0.4914 last 0.4914 rows 24 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3762192 | kv3_pc | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_5_place_dp | 3.9 | last meaningful line 1.5 h ago (66/66 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | tt_setup_repair_grt | 7.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-318528 | kv3_pv_v3 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 9.0 | drt_violations best 38145 last 38145 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-3962008 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-192628-1953 | 192628 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2733618-26113 | 2733618 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3735756_pg_12256 | so_3735756_pg_12256 | pg_check | 0.6 | last meaningful line 0.1 h ago (1016/1016 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_3957118_pg_25562 | so_3957118_pg_25562 | pg_check | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00__cl1b5a6458-2519876 | cbf_q00 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6621/6621 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 5_1_grt | 6.7 | last meaningful line 2.0 h ago (272/1281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (276/276 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 11.6 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 1.3 h ago (73/82 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.7 | last meaningful line 1.0 h ago (73/81 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.7 | last meaningful line 1.3 h ago (73/85 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 16715.1 last 16715.1 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 100528 last 100528 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 78016.4 last 78016.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | tt_setup_repair | 3.7 | repair_TNS best 7401.07 last 7401.07 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 6.5 | last meaningful line 0.2 h ago (285/1290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | tt_setup_repair | 6.8 | repair_TNS best 796.44 last 796.44 rows 344 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 9.4 | repair_TNS best 1167.4 last 1167.4 rows 350 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 8.3 | last meaningful line 2.3 h ago (281/1290 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 5_1_grt | 11.1 | last meaningful line 0.3 h ago (175/175 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 5_1_grt | 10.8 | last meaningful line 0.2 h ago (176/176 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | pregrt_ff_hold | 9.3 | repair_TNS best 249877 last 249877 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 9.2 | last meaningful line 0.1 h ago (2090/2096 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | tt_setup_measure_grt | 8.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 6.7 | last meaningful line 0.3 h ago (272/273 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 65.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | eco2-v2-567256 | eco2-v2 | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1147060-12779 | 1147060 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| intel1 | otc-2691352-925 | 2691352 | grt | 1.0 | last meaningful line 0.3 h ago (39/49 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | otc-860890-12301 | 860890 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 1.5 h ago (66/66 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | wonderful_curie | wonderful_curie | make | 1.1 | last meaningful line 0.0 h ago (895/895 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 12.5 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_1_grt | 6.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_1_grt | 6.0 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 8.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | pregrt_ff_hold | 6.2 |  | KEEP: /kv3_pv_v5e/pregrt_ff_hold	FRK-HOLDFLOW	HOLDFLOW-1203 temporary: one-row pre-GRT |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 43.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 8.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 14.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 13.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 68 last 72 rows 55 | before-window best 105852, window best 68 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 12.8 | drt_violations best 978 last 978 rows 6 | before-window best 169172, window best 978 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 37.5 | drt_violations best 85 last 85 rows 40 | before-window best 1292, window best 85 | PROGRESS: drt_violations improved 93.4 % in window |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 7.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | pregrt_ff_hold | 1.4 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 2.9 | grt_overflow best 0 last 496 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 11.1 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_1_grt | 8.6 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 56.6 | drt_violations best 4 last 4 rows 56 | before-window best 114, window best 4 | PROGRESS: drt_violations improved 96.5 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3500987 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3494893 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 14.3 | drt_violations best 1146 last 1146 rows 16 | before-window best 5978, window best 1146 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 28.1 | drt_violations best 6280 last 6280 rows 23 | before-window best 6520, window best 6280 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 13.7 | drt_violations best 91547 last 91547 rows 6 | before-window best 145095, window best 91547 | PROGRESS: drt_violations improved 36.9 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 4.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 40.4 | drt_violations best 161824 last 161824 rows 6 | before-window best 182063, window best 161824 | PROGRESS: drt_violations improved 11.1 % in window |  |

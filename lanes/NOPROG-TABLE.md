# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 22:47 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 29, 'UNSIGNABLE': 1, 'GRT-LABEL': 29, 'YOUNG': 193, 'NO-DATA': 15, 'KEEP': 7, 'EXCLUDED': 9, 'PROGRESS': 28}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 19.2 | repair_TNS best 122457 last 122457 rows 3 | before-window best 123847, window best 122457 | NO-PROGRESS: repair_TNS best 122457 vs 123847 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-3427169 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2.5 h | CANCELLED |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3912774 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best 168182 | NO-PROGRESS: repair_TNS best 168182 vs 168182 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2083536 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 232447 last 232447 rows 1 | before-window best 232447, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 9.7 | last meaningful line 6.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 9.6 | last meaningful line 6.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 9.7 | last meaningful line 6.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3596135 | col_h10_r1__t1 | 5_1_grt | 4.2 | grt rounds 5 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 -> 25:18865 | UNSIGNABLE: GRT overflow flat: overflow 12652 at iteration 20 -> 18865 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 20.8 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2289857 | col_h10_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 205.12 last 205.12 rows 1 | before-window best 205.12, window best 205.12 | NO-PROGRESS: repair_TNS best 205.12 vs 205.12 before window: < 2 % in 2 h | CANCELLED |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-708576 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2641474 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3107196 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 81233.5 last 81233.5 rows 1 | before-window best 81233.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3146232 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-3121497 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2781744 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 62759.5 last 62759.5 rows 1 | before-window best 62759.5, window best 62759.5 | NO-PROGRESS: repair_TNS best 62759.5 vs 62759.5 before window: < 2 % in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2938881 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3167168 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-2821399 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2741998 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | CANCELLED |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2950120 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best 213821 | NO-PROGRESS: repair_TNS best 213821 vs 213821 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 13.0 | last meaningful line 9.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2508735 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best 185946 | NO-PROGRESS: repair_TNS best 185946 vs 185946 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-133511 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 73441.5 last 73441.5 rows 1 | before-window best 73441.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 21.0 | last meaningful line 11.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 11.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 77863.2 last 77863.2 rows 1 | before-window best 77863.2, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 13.1 | last meaningful line 11.5 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 8.8 | last meaningful line 6.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.2 | last meaningful line 6.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.1 | last meaningful line 6.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3547875 | kit | 5_1_grt | 3.1 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 19.2 | grt rounds 2 overflow 5:49061 -> 10:38244 | GRT-LABEL: DESIGN-FAIL: overflow 38244 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 5.5 | grt rounds 2 overflow 5:22615 -> 10:6397 | GRT-LABEL: DESIGN-FAIL: overflow 6397 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 6.8 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 19.0 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 21.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 4.6 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 12.8 | grt rounds 5 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 16.2 | grt rounds 4 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 13.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 13.2 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 13.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.8 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.3 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 9.5 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: overflow 33211 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 14.8 | grt rounds 2 overflow 5:39454 -> 10:40675 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 5_1_grt | 14.6 | grt rounds 2 overflow 5:37307 -> 10:21589 | GRT-LABEL: DESIGN-FAIL: overflow 21589 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 19.6 | grt rounds 2 overflow 5:58755 -> 10:45182 | GRT-LABEL: DESIGN-FAIL: overflow 45182 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 5_1_grt | 6.1 | grt rounds 4 overflow 5:35112 -> 10:30094 -> 15:25077 -> 20:21416 | GRT-LABEL: DESIGN-FAIL: overflow 30094 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 5_1_grt | 6.2 | grt rounds 4 overflow 5:21341 -> 10:8990 -> 15:5176 -> 20:4485 | GRT-LABEL: DESIGN-FAIL: overflow 8990 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 6.2 | grt rounds 3 overflow 5:58162 -> 10:21815 -> 15:13056 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 6.2 | grt rounds 3 overflow 5:20452 -> 10:6909 -> 15:3559 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 6.2 | grt rounds 5 overflow 5:5592 -> 10:3333 -> 15:2136 -> 20:2061 -> 25:828 | GRT-LABEL: DESIGN-FAIL: overflow 3333 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 6.2 | grt rounds 4 overflow 5:4417 -> 10:2225 -> 15:1346 -> 20:1036 | GRT-LABEL: DESIGN-FAIL: overflow 2225 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 6.1 | grt rounds 4 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q11-2995280 | cbf_q11 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | tt_setup_repair | 4.5 | repair_TNS best 6710.59 last 6710.59 rows 136 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2024570 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2030413 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_1_grt | 4.4 | last meaningful line 0.5 h ago (1283/2305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2002448 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2802099 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | repair_Remaining best 32653 last 32653 rows 72 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2504229 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 573 last 573 rows 5 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 112726 last 112726 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 17929 last 17929 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 106277 last 106277 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-3606539 | kit | pregrt_ff_hold | 3.1 | repair_Violations best 499 last 499 rows 23 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_1_grt | 1.6 | last meaningful line 1.0 h ago (300/1310 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-3104307 | kv3_hub_Eo | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-3476347 | kv3_pv_v6n | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (8075/8075 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 3.2 | last meaningful line 0.7 h ago (282/1292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | 5_2_route | 4.6 | drt_violations best 459 last 459 rows 10 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | postcts_gate_TT | 4.3 | last meaningful line 0.0 h ago (43770/43770 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | hat_gate_before_TT | 3.9 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 4.3 | repair_TNS best 3920.74 last 3920.74 rows 5 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 5.0 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.6 | last meaningful line 5.8 h ago (61/61 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1301903 | cbn_q01 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | postcts_gate_FF | 7.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | 5_2_route | 7.6 | drt_violations best 61125 last 61125 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-336272 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 12016.8 last 12016.8 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_TT | 12.0 | last meaningful line 0.1 h ago (1061/1061 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1e-3281488 | kv3_pv_v1e | hold_gate | 2.3 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-1058694 | kv3_pv_v4n | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (7447/7447 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-2815485 | kv3_pv_v5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7268/7268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3363349 | kv3_pv_v5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6751/6751 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | postcts_gate_TT | 3.8 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | 5_2_route | 5.1 | drt_violations best 7773 last 7773 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-1096566 | slice_station__t24 | abstract_exact | 5.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | postcts_gate_TT | 3.8 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3682666 | slw_hc2 | 3_4_place_resized | 2.1 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | abstract_exact | 10.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.9 | last meaningful line 5.3 h ago (48/48 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | eco2-fin-3484618 | eco2-fin | 6_report | 0.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2616114-19586 | 2616114 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2835563-30273 | 2835563 | merged_4 | 0.7 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2835564-27774 | 2835564 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2930633-18187 | 2930633 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3149368-26656 | 3149368 | merged_0 | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | s81-fitonly-kit | s81-fitonly-kit | K1b-sbr | 1.9 | last meaningful line 1.8 h ago (12/12 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-192755 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 1.0 h ago (70/95 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 10.5 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 10.7 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-4052287 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 7382.09 last 7382.09 rows 231 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 9.8 | last meaningful line 0.2 h ago (280/1286 lines) | YOUNG: evidence 0.5 h < 6 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (309/310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (6999/6999 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_2_route | 10.5 | drt_violations best 64 last 71 rows 37 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | pregrt_ff_hold | 6.2 | repair_TNS best 249877 last 249877 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-2318839 | sle_st_a_v1 | 5_2_route | 4.6 | drt_violations best 9961 last 9961 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 4.6 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-3416296 | slice_station__t40 | abstract_exact | 6.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (1784/1815 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3054666 | slice_station__t6 | 5_2_route | 4.2 | drt_violations best 16198 last 16198 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | otc-162528-15280 | 162528 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | otc-2473092-24103 | 2473092 | deck_pin | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 6.7 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 6.9 | drt_violations best 78856 last 78856 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2393897 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.4794 last 0.4794 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (7789/7789 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-3518346 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 6906.9 last 6906.9 rows 87 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2825254 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3215938 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3214043 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_TNS best 28762.8 last 28762.8 rows 55 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2817125 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2925948 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (3473/3486 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_1_grt | 7.2 | repair_TNS best 2924.52 last 2924.52 rows 83 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (3806/3834 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.3 h ago (1276/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_1_grt | 6.2 | last meaningful line 0.3 h ago (2319/3530 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-3536887 | kv3_pv_v2e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-508745 | kv3_pv_v4n | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (9055/9055 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3126004 | kv3_pv_v7e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-1479796 | serdes__t1 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 6.7 | drt_violations best 22 last 22 rows 23 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 6.7 | drt_violations best 483 last 483 rows 15 | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | hat_gate_after_TT | 2.9 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (253/254 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (737/743 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | hat_gate_before_TT | 2.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (631/663 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 2.4 | last meaningful line 1.8 h ago (1421/1421 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 10.1 | last meaningful line 2.3 h ago (1283/2322 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 12.5 | last meaningful line 4.5 h ago (1283/2325 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (1281/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | generate_abstract | 10.3 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | tt_setup_repair | 2.7 | repair_TNS best 8061.09 last 8061.09 rows 51 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 13557 last 13557 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 17.1 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 12.5 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3686810 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 22127 last 22127 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 10.5 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (8763/8763 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-3352805 | kv3_hg_v1p6 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-3353572 | kv3_hgi_v3 | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 7.4 | repair_TNS best 2012.16 last 2012.16 rows 141 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | eco2-base-311273 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1661054-22832 | 1661054 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_1710227_ff_50315 | so_1710227_ff_50315 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | so_1710227_tt_50315 | so_1710227_tt_50315 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | acl-1293852 | acl | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-3578959 | acl | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-3727922 | acl | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 7.6 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 12.1 | last meaningful line 3.2 h ago (1288/2314 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2354589 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 100082 last 100082 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-87751 | dsdv_slice_lepw_mu_LP__t2 | 3_3_place_gp | 0.7 | overflow best 0.7284 last 0.7312 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-645107 | kv3_hg_v1p3__r838481cd7 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8732 last 0.8732 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-3292196 | kv3_hg_v1p4 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line -0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8513 last 8513 rows 779 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8303 last 0.8373 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.3183 last 0.3183 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2297599 | kv3_pv_v3 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (11231/11231 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (9614/9614 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-2127805 | ot_s81sl_leaf__t32 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (3630/3630 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 7.7 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-738347 | slw_su_l1 | 3_3_place_gp | 0.4 | overflow best 0.2549 last 0.2549 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.4 | repair_Remaining best 230447 last 230447 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-4038924 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.8 | overflow best 0.6171 last 0.6171 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 2.7 | last meaningful line 2.3 h ago (1514/1514 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-1021193-11256 | 1021193 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-503791-1800 | 503791 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-855456-8482 | 855456 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-9476-30604 | 9476 | signoff | 4.9 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | so_263570_ff_79028 | so_263570_ff_79028 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | so_263570_tt_79028 | so_263570_tt_79028 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | tiles_head_r21_native_tiles_t25_2 | tiles_head_r21_native_tiles_t25_2 | drt | 0.7 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_26 | tiles_head_r21_native_tiles_t25_26 | drt | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4158899 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pvc9270d09-4141218 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | tt_setup_repair | 4.1 | repair_TNS best 31003.3 last 31003.3 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | tt_setup_repair | 4.5 | repair_TNS best 27179.6 last 27179.6 rows 93 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1432567 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-583029 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-133261 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-134986 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.2 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | tt_setup_repair | 3.6 | repair_TNS best 1524.39 last 1524.39 rows 304 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | pregrt_ff_hold | 3.6 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 4.6 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | postcts_gate_FF | 4.6 | last meaningful line 0.0 h ago (615/615 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-725433 | slice_station__t30 | generate_abstract | 4.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | hat_gate_after_FF | 3.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 4.7 | last meaningful line 0.2 h ago (9132/9132 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (5620/5620 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 4.6 | last meaningful line 0.5 h ago (288/289 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | 5_2_route | 4.7 | drt_violations best 57266 last 57266 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | hat_gate_after_TT | 4.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | qc-q4-i13-1201 | qc-q4-i13 | - | 1.7 |  | NO-DATA: no log found |  |
| intel1 | qc-q4-i7-1201 | qc-q4-i7 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | acl-397892 | acl | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 10.4 | drt_violations best 100398 last 100398 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3404876 | col_h9_r1__t1 | tt_setup_repair | 2.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 9.3 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2788713 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: evidence 2.5 h < 2.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 15.6 | last meaningful line 2.0 h ago (318/1327 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | postcts_gate_TT | 18.9 | last meaningful line 0.1 h ago (774/774 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 12.5 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 6.2 | last meaningful line 3.5 h ago (280/1309 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 6.2 | last meaningful line 3.0 h ago (282/1309 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 6.1 | last meaningful line 3.2 h ago (282/1308 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 6_report | 20.5 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 15.8 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-3219933 | acl | - | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-3797364 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2127241 | kv3_pc_v1 | 3_4_place_resized | 2.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1938745 | kv3_pc_v1 | 3_5_place_dp | 2.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1953841 | kv3_pc_v1 | 3_5_place_dp | 2.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 9.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | 5_2_route | 9.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 10.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 4_2_tapbal_grt | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | eco2-base-1943853 | eco2-base | - | 2.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | acl-1047509 | acl | loop | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_acl-1447825 | col_acl | 4_1_cts | 0.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.7 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 20.9 | drt_violations best 3 last 3 rows 46 | before-window best 145882, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 12.8 | drt_violations best 488 last 787 rows 29 | before-window best 525, window best 488 | PROGRESS: drt_violations improved 7.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | tt_setup_repair | 1.9 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 13.2 | drt_violations best 75651 last 75651 rows 3 | before-window best 301390, window best 75651 | PROGRESS: drt_violations improved 74.9 % in window |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 12.8 | drt_violations best 1 last 1 rows 49 | before-window best 99, window best 1 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 6.5 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t13-249432 | serdes__t13 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t2-1823478 | serdes__t2 | 3_5_place_dp | 1.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 21.0 | drt_violations best 28 last 28 rows 44 | before-window best 89, window best 28 | PROGRESS: drt_violations improved 68.5 % in window |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | pregrt_ff_hold | 4.5 | last meaningful line 0.0 h ago (218/218 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | tt_setup_repair | 4.5 | repair_TNS best 0 last 0 rows 154 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

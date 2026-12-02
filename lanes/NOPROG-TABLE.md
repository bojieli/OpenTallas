# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 20, 'UNSIGNABLE': 2, 'GRT-LABEL': 28, 'YOUNG': 193, 'NO-DATA': 9, 'KEEP': 6, 'EXCLUDED': 7, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3912774 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best 168182 | NO-PROGRESS: repair_TNS best 168182 vs 168182 before window: < 2 % in 2.5 h | CANCELLED |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2083536 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 53852.9 last 53852.9 rows 1 | before-window best 53852.9, window best 53852.9 | NO-PROGRESS: repair_TNS best 53852.9 vs 53852.9 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 9.9 | last meaningful line 6.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 10.0 | last meaningful line 6.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 9.8 | last meaningful line 6.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 9.9 | last meaningful line 6.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3596135 | col_h10_r1__t1 | 5_1_grt | 4.5 | grt rounds 5 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 -> 25:18865 | UNSIGNABLE: GRT overflow flat: overflow 12652 at iteration 20 -> 18865 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 21.0 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-336272 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 12016.8 last 12016.8 rows 1 | before-window best 12016.8, window best 12016.8 | NO-PROGRESS: repair_TNS best 12016.8 vs 12016.8 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-4052287 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best 263529 | NO-PROGRESS: repair_TNS best 263529 vs 263529 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3214043 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3107196 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 81233.5 last 81233.5 rows 1 | before-window best 81233.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 13.5 | last meaningful line 10.0 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2508735 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best 185946 | NO-PROGRESS: repair_TNS best 185946 vs 185946 before window: < 2 % in 2.5 h | CANCELLED |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-133511 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 73441.5 last 73441.5 rows 1 | before-window best 73441.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 21.2 | last meaningful line 12.1 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2788713 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 230321 last 230321 rows 1 | before-window best 230321, window best 230321 | NO-PROGRESS: repair_TNS best 230321 vs 230321 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 5_1_grt | 6.7 | grt rounds 5 overflow 5:21341 -> 10:8990 -> 15:5176 -> 20:4485 -> 25:4850 | UNSIGNABLE: GRT overflow flat: overflow 4485 at iteration 20 -> 4850 at iteration 25: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 13.6 | last meaningful line 12.0 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.3 | last meaningful line 6.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.7 | last meaningful line 7.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.6 | last meaningful line 6.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3547875 | kit | 5_1_grt | 3.4 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_1_grt | 1.9 | grt rounds 2 overflow 5:23062 -> 10:16361 | GRT-LABEL: DESIGN-FAIL: overflow 16361 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 19.5 | grt rounds 2 overflow 5:49061 -> 10:38244 | GRT-LABEL: DESIGN-FAIL: overflow 38244 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:72475 -> 10:42194 | GRT-LABEL: DESIGN-FAIL: overflow 42194 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 5.7 | grt rounds 2 overflow 5:22615 -> 10:6397 | GRT-LABEL: DESIGN-FAIL: overflow 6397 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 7.0 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 19.3 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 22.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 5.1 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 13.3 | grt rounds 5 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 16.7 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 13.8 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 13.7 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 14.2 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.3 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 10.0 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: overflow 33211 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 5_1_grt | 15.1 | grt rounds 2 overflow 5:37307 -> 10:21589 | GRT-LABEL: DESIGN-FAIL: overflow 21589 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 20.1 | grt rounds 2 overflow 5:58755 -> 10:45182 | GRT-LABEL: DESIGN-FAIL: overflow 45182 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 5_1_grt | 6.6 | grt rounds 4 overflow 5:35112 -> 10:30094 -> 15:25077 -> 20:21416 | GRT-LABEL: DESIGN-FAIL: overflow 30094 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 6.7 | grt rounds 3 overflow 5:58162 -> 10:21815 -> 15:13056 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 6.7 | grt rounds 3 overflow 5:20452 -> 10:6909 -> 15:3559 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 6.7 | grt rounds 4 overflow 5:4417 -> 10:2225 -> 15:1346 -> 20:1036 | GRT-LABEL: DESIGN-FAIL: overflow 2225 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 6.6 | grt rounds 4 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q11-2995280 | cbf_q11 | 3_3_place_gp | 0.6 | overflow best 0.2089 last 0.2089 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | tt_setup_repair | 4.8 | repair_TNS best 35.791 last 35.791 rows 21 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | tt_setup_repair | 3.9 | repair_TNS best 54958.3 last 54958.3 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2024570 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2030413 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (2330/3362 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2002448 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2504229 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 112726 last 112726 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 17929 last 17929 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 23943 last 23943 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-3104307 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-3476347 | kv3_pv_v6n | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (8152/8152 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | 5_2_route | 4.9 | drt_violations best 62 last 62 rows 12 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | postcts_gate_FF | 4.5 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | postcts_gate_TT | 5.1 | last meaningful line 0.0 h ago (1567/1567 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_2_route | 4.5 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 4.5 | repair_TNS best 2879.49 last 2879.49 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 5.2 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1301903 | cbn_q01 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (534/534 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_TT | 12.3 | last meaningful line 0.3 h ago (1061/1061 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-1058694 | kv3_pv_v4n | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7537/7537 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-2815485 | kv3_pv_v5 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7295/7295 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3363349 | kv3_pv_v5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7092/7092 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (1059/1059 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | 5_2_route | 5.3 | drt_violations best 7773 last 7773 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-1096566 | slice_station__t24 | abstract_exact | 5.7 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3682666 | slw_hc2 | 3_5_place_dp | 2.4 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | abstract_exact | 10.8 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.2 | last meaningful line 5.5 h ago (48/48 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | otc-2616114-19586 | 2616114 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2930633-18187 | 2930633 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3149368-26656 | 3149368 | parent_only_8 | 0.7 | last meaningful line -0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_174223_ff_22981 | so_174223_ff_22981 | merged_gds_drc | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_174223_tt_22981 | so_174223_tt_22981 | merged_gds_drc | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | 5_2_route | 7.3 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-192755 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.5 h ago (70/101 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | tt_setup_repair | 3.0 | repair_TNS best 161528 last 161528 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 11.0 | drt_violations best 164869 last 164869 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 11.2 | drt_violations best 170569 last 170569 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 232 last 232 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 56 last 89 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 67 last 67 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 104999 last 104999 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (309/1314 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (7043/7043 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_2_route | 11.0 | drt_violations best 64 last 71 rows 50 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-2318839 | sle_st_a_v1 | 5_2_route | 5.1 | drt_violations best 725 last 725 rows 8 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 5.1 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3054666 | slice_station__t6 | 5_2_route | 4.7 | drt_violations best 16198 last 16198 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | so_3414159_ff_52421 | so_3414159_ff_52421 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_3414159_tt_52421 | so_3414159_tt_52421 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (143/143 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 7.4 | drt_violations best 78856 last 78856 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-41171 | cbn_q01 | 2_1_floorplan | 0.1 | repair_Viol best 5868 last 5868 rows 73 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2393897 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.3 h ago (320/320 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-3518346 | col_h9_r1__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2825254 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3215938 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2817125 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3721128 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2925948 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1279/1280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (1278/1279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | postcts_gate_FF | 6.3 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | postcts_gate_FF | 7.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (1168/1168 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.5 h ago (1278/1279 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | postcts_gate_TT | 6.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 2_1_floorplan | 0.4 | repair_Viol best 3382 last 3382 rows 47 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v2e-3536887 | kv3_pv_v2e | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (9161/9161 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3126004 | kv3_pv_v7e | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-1479796 | serdes__t1 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (281/1291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-3796436 | serdes__t1 | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 7.2 | drt_violations best 21 last 21 rows 27 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 7.2 | drt_violations best 456 last 456 rows 16 | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | postcts_gate_FF | 3.4 | last meaningful line -0.0 h ago (6630/6630 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 5_2_route | 3.6 | drt_violations best 14953 last 14953 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | postcts_gate_FF | 4.7 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | postcts_gate_FF | 3.3 | last meaningful line 0.0 h ago (751/751 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 2.9 | last meaningful line 2.3 h ago (1421/1421 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.1 h ago (70/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 10.6 | repair_Remaining best 199069 last 199069 rows 7 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 13.0 | last meaningful line 5.0 h ago (1283/2329 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 7.7 | drt_violations best 103168 last 103168 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | abstract_exact | 10.8 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 50416.4 last 50416.4 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 13557 last 13557 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 17.6 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 13.0 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3686810 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 61189.7 last 61189.7 rows 70 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 13825 last 13825 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (8777/8777 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 7.9 | repair_TNS best 628.666 last 628.666 rows 262 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | acl-3727922 | acl | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 8.1 | drt_violations best 74964 last 74964 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 12.6 | last meaningful line 3.7 h ago (1288/2316 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2354589 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 100082 last 100082 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-87751 | dsdv_slice_lepw_mu_LP__t2 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-645107 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 0.9 | overflow best 0.5721 last 0.5721 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | hat_gate_after_TT | 15.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.4035 last 0.4035 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8363 last 0.8856 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.7863 last 0.7863 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.6416 last 0.6416 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2297599 | kv3_pv_v3 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (11251/11251 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1699575 | kv3_pv_v4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6356 last 0.6356 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | 4_1_cts | 3.7 | last meaningful line 0.3 h ago (9617/9617 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-2127805 | ot_s81sl_leaf__t32 | 5_1_grt | 3.8 | last meaningful line 0.3 h ago (292/1298 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 8.2 | last meaningful line 0.2 h ago (275/1280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (45/45 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-4038924 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.3 | overflow best 0.1842 last 0.3202 rows 62 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 3.2 | last meaningful line 2.8 h ago (1514/1514 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-1021193-11256 | 1021193 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1580178-5369 | 1580178 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1823065-15385 | 1823065 | gen_lint_yosys | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2431087-11098 | 2431087 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-503791-1800 | 503791 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-855456-8482 | 855456 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-9476-30604 | 9476 | signoff | 5.4 | last meaningful line 5.3 h ago (3/3 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | so_263570_ff_79028 | so_263570_ff_79028 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | so_263570_tt_79028 | so_263570_tt_79028 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | tiles_head_r21_native_tiles_t15_11 | tiles_head_r21_native_tiles_t15_11 | drt | 0.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_2 | tiles_head_r21_native_tiles_t25_2 | drt | 1.2 | last meaningful line 0.0 h ago (683/683 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4158899 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pvc9270d09-4141218 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | tt_setup_measure | 4.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | tt_setup_repair | 4.4 | repair_TNS best 13069.8 last 13069.8 rows 98 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | tt_setup_repair | 4.7 | repair_TNS best 8441.93 last 8441.93 rows 174 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-973520 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1432567 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-583029 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-133261 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-134986 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.4 | last meaningful line 1.5 h ago (49/49 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | tt_setup_repair | 3.8 | repair_TNS best 775.355 last 775.355 rows 384 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 4.1 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 5.0 | last meaningful line 0.3 h ago (298/299 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 4.9 | last meaningful line 0.5 h ago (286/287 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 4.9 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-725433 | slice_station__t30 | abstract_exact | 4.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 4.9 | last meaningful line 0.3 h ago (9132/9132 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (5743/5744 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 4.9 | drt_violations best 72383 last 72383 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | 5_2_route | 4.9 | drt_violations best 57266 last 57266 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | qc-q4-i13-1201 | qc-q4-i13 | - | 2.0 |  | NO-DATA: no log found |  |
| intel1 | qc-q4-i7-1201 | qc-q4-i7 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | acl-397892 | acl | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 10.9 | drt_violations best 100398 last 100398 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3404876 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 50847 last 50847 rows 231 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 112539 last 112539 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 16.1 | last meaningful line 2.5 h ago (318/1328 lines) | YOUNG: evidence 3.0 h < 6 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 19.4 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 13.0 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 6.7 | last meaningful line 4.0 h ago (280/1311 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 6.7 | last meaningful line 3.5 h ago (282/1312 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 6.6 | last meaningful line 3.7 h ago (282/1310 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 6.7 | last meaningful line 4.0 h ago (281/1312 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | generate_abstract | 21.0 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 16.3 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-144594 | acl | 4_1_cts | 0.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2127241 | kv3_pc_v1 | 3_5_place_dp | 3.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1938745 | kv3_pc_v1 | 3_5_place_dp | 3.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1953841 | kv3_pc_v1 | 3_5_place_dp | 3.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 10.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | 5_2_route | 10.1 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 11.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 4_2_tapbal_grt | 1.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_acl-1447825 | col_acl | pregrt_ff_hold | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 2_2_floorplan_macro | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 19.4 | repair_TNS best 117587 last 117587 rows 10 | before-window best 123847, window best 117587 | PROGRESS: repair_TNS improved 5.1 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 0 last 0 rows 14 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 21.2 | drt_violations best 3 last 3 rows 49 | before-window best 145882, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 13.1 | drt_violations best 488 last 787 rows 29 | before-window best 498, window best 488 | PROGRESS: drt_violations improved 2.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 10.3 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 13.7 | drt_violations best 75651 last 75651 rows 3 | before-window best 301390, window best 75651 | PROGRESS: drt_violations improved 74.9 % in window |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 13.3 | drt_violations best 1 last 1 rows 49 | before-window best 51, window best 1 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 7.0 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3725795 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t13-249432 | serdes__t13 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 21.5 | drt_violations best 28 last 28 rows 46 | before-window best 80, window best 28 | PROGRESS: drt_violations improved 65.0 % in window |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | pregrt_ff_hold | 1.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_1_grt | 4.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.8 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.7 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | pregrt_ff_hold | 3.8 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |

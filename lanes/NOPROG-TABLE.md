# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 23:47 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 25, 'UNSIGNABLE': 2, 'GRT-LABEL': 29, 'NO-DATA': 9, 'YOUNG': 200, 'KEEP': 7, 'EXCLUDED': 16, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2002448 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2504229 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 2186.47 last 2186.47 rows 1 | before-window best 2186.47, window best 2186.47 | NO-PROGRESS: repair_TNS best 2186.47 vs 2186.47 before window: < 2 % in 2 h | CANCELLED |
| epyc10 | dpkit-kv3_pv_v6n-3476347 | kv3_pv_v6n | tt_setup_repair | 4.2 | repair_Remaining best 142909 last 142909 rows 205 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -374.87 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 10.6 | last meaningful line 6.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 10.7 | last meaningful line 7.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 10.6 | last meaningful line 7.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 10.7 | last meaningful line 7.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 21.8 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.9 | last meaningful line 6.3 h ago (48/48 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-4052287 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best 263529 | NO-PROGRESS: repair_TNS best 263529 vs 263529 before window: < 2 % in 2.5 h | CANCELLED |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-3518346 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2825254 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3215938 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2817125 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 14.0 | last meaningful line 10.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4158899 | col_h10_r0_p4__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 59430.3 last 59430.3 rows 1 | before-window best 59430.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h10_r0_p4__t1__pvc9270d09-4141218 | col_h10_r0_p4__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 107376 last 107376 rows 1 | before-window best 107376, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1432567 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 132581 last 132581 rows 1 | before-window best 132581, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-583029 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 108008 last 108008 rows 1 | before-window best 108008, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-133261 | col_h9_r2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 162002 last 162002 rows 1 | before-window best 162002, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-134986 | col_h9_r2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 162002 last 162002 rows 1 | before-window best 162002, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 22.0 | last meaningful line 12.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 12.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 5_1_grt | 7.2 | grt rounds 5 overflow 5:21341 -> 10:8990 -> 15:5176 -> 20:4485 -> 25:4850 | UNSIGNABLE: GRT overflow flat: overflow 4485 at iteration 20 -> 4850 at iteration 25: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 14.1 | last meaningful line 12.5 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 9.8 | last meaningful line 7.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.3 | last meaningful line 7.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.1 | last meaningful line 7.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3547875 | kit | 5_1_grt | 4.1 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 4.1 | grt rounds 2 overflow 5:55270 -> 10:14024 | GRT-LABEL: DESIGN-FAIL: overflow 14024 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_1_grt | 2.6 | grt rounds 2 overflow 5:23062 -> 10:16361 | GRT-LABEL: DESIGN-FAIL: overflow 16361 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 20.2 | grt rounds 2 overflow 5:49061 -> 10:38244 | GRT-LABEL: DESIGN-FAIL: overflow 38244 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 4.2 | grt rounds 3 overflow 5:72475 -> 10:42194 -> 15:25005 | GRT-LABEL: DESIGN-FAIL: overflow 42194 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 6.5 | grt rounds 2 overflow 5:22615 -> 10:6397 | GRT-LABEL: DESIGN-FAIL: overflow 6397 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 7.8 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 20.0 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 22.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 5.6 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 13.8 | grt rounds 5 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 17.2 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 14.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 14.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 14.2 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 14.2 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 14.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 14.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.8 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 10.5 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: overflow 33211 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 11.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 5_1_grt | 15.6 | grt rounds 2 overflow 5:37307 -> 10:21589 | GRT-LABEL: DESIGN-FAIL: overflow 21589 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 16.7 | grt rounds 2 overflow 5:48111 -> 10:43461 | GRT-LABEL: DESIGN-FAIL: overflow 43461 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 20.7 | grt rounds 2 overflow 5:58755 -> 10:45182 | GRT-LABEL: DESIGN-FAIL: overflow 45182 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 5_1_grt | 7.2 | grt rounds 4 overflow 5:35112 -> 10:30094 -> 15:25077 -> 20:21416 | GRT-LABEL: DESIGN-FAIL: overflow 30094 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 7.2 | grt rounds 4 overflow 5:58162 -> 10:21815 -> 15:13056 -> 20:12167 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 7.2 | grt rounds 4 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 7.2 | grt rounds 4 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-col-h9-r1--t1--cl49d7a23e--pvc22584f3-dump-1223337 | col-h9-r1--t1--cl49d7a23e--pvc22584f3-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-316196 | col_h10_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.2255 last 0.2255 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-285419 | col_h10_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | hold_gate | 4.7 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2024570 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2030413 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-280371 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | repair_Remaining best 34653 last 34653 rows 70 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1243980 | col_h9_r1__t1 | rtl_lint | 0.0 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | abstract_exact | 9.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 16058 last 16058 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_2_route | 10.3 | drt_violations best 1000 last 1000 rows 5 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 101163 last 101163 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-308621 | col_h9_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-487398 | dsdv_slice_lepe_nh_mus_LP__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1996 last 0.1996 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Eo-3104307 | kv3_hub_Eo | 3_3_place_gp | 1.2 | overflow best 0.0974 last 0.0974 rows 121 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5175/5175 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 4.8 | last meaningful line 0.8 h ago (283/1292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-1070108 | serdes__t3 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | generate_abstract | 5.6 | last meaningful line 0.2 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | postcts_gate_FF | 5.8 | last meaningful line -0.0 h ago (21892/21892 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (826/852 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_2_route | 5.3 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_2_route | 5.2 | drt_violations best 17674 last 17674 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 5.3 | repair_TNS best 43.405 last 43.405 rows 9 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 6.0 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-310067 | slw_su_c | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | postcts_gate_FF | 8.0 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | tt_setup_repair | 4.4 | repair_TNS best 9638.07 last 9638.07 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_TT | 13.0 | last meaningful line 0.3 h ago (2694/2694 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.6806 last 0.6806 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.43 last 0.43 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1508627 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1357216 | kv3_pv_v12e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-1226160 | kv3_pv_v2 | 2_1_floorplan | 0.2 | repair_Viol best 128 last 128 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v2n-1475378 | kv3_pv_v2n | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-1058694 | kv3_pv_v4n | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (7686/7686 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-2815485 | kv3_pv_v5 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7505/7505 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3363349 | kv3_pv_v5 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (7338/7338 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 5_2_route | 4.8 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | 6_report | 6.1 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (269/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1013561-15630 | 1013561 | signoff | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1325819-31771 | 1325819 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-423456-21570 | 423456 | shorts | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-423457-12570 | 423457 | shorts | 0.6 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-192755 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.0 h ago (70/101 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | tt_setup_repair | 3.6 | repair_TNS best 6594.19 last 6594.19 rows 103 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6580/6580 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6864/6864 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | tt_setup_repair | 3.5 | repair_TNS best 66427.6 last 66427.6 rows 210 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 11.5 | drt_violations best 164869 last 164869 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 11.7 | drt_violations best 170569 last 170569 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-395565 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-405996 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-268258 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 104999 last 104999 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 96166 last 96166 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | hat_gate_after_FF | 10.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r889141819-110453 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (304/306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v5-4180251 | kv3_hgi_v5 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (5797/5797 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 3.3 | last meaningful line 1.0 h ago (309/1316 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-309192 | kv3_pc | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-53136 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8515 last 8515 rows 540 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-4171483 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8510 last 8510 rows 826 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (7375/7375 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | abstract_exact | 11.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_1_grt | 7.2 | repair_Remaining best 383099 last 383099 rows 61 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-2318839 | sle_st_a_v1 | 5_2_route | 5.6 | drt_violations best 28 last 28 rows 14 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 5.6 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3054666 | slice_station__t6 | 5_2_route | 5.2 | drt_violations best 1863 last 1863 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | otc-489521-30489 | 489521 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (267/267 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 7.9 | drt_violations best 78856 last 78856 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-41171 | cbn_q01 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.5904 last 0.5904 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 0.8 h ago (72/81 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 87035.5 last 87035.5 rows 140 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.1 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.1 h ago (1152/1152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.2 h ago (2316/3346 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.1 h ago (1154/1154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 2_1_floorplan | 0.9 | repair_Viol best 3382 last 3382 rows 206 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-208397 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1342/1342 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-3536887 | kv3_pv_v2e | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (316/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1029712 | kv3_pv_v5 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (9196/9196 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3126004 | kv3_pv_v7e | 3_3_place_gp | 1.3 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | tt_setup_repair | 1.7 | repair_TNS best 93199.7 last 93199.7 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-3796436 | serdes__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8742 last 0.8742 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | 5_2_route | 3.9 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 5_2_route | 4.1 | drt_violations best 14953 last 14953 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | postcts_gate_FF | 5.2 | last meaningful line 0.0 h ago (441/441 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 3.4 | last meaningful line 2.8 h ago (1421/1421 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 7.9 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.6 h ago (70/94 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 11.1 | repair_Remaining best 135069 last 135069 rows 71 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 13.5 | last meaningful line 5.5 h ago (1283/2333 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 8.2 | drt_violations best 103168 last 103168 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 7.5 | drt_violations best 111383 last 111383 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 50416.4 last 50416.4 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 50153.8 last 50153.8 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 13557 last 13557 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 18.1 | last meaningful line 0.3 h ago (1302/1303 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 13.5 | drt_violations best 179943 last 179943 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-720049 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 206 last 206 rows 11 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 11.5 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | 4_1_cts | 4.4 | last meaningful line 0.2 h ago (8907/8907 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-693721 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 8.4 | repair_TNS best 29.455 last 29.455 rows 388 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-761647 | kv3_pv_v7 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_696613_ff_28373 | so_696613_ff_28373 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_696613_tt_28373 | so_696613_tt_28373 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | acl-3727922 | acl | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 8.6 | drt_violations best 74964 last 74964 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-3335199 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 13.1 | last meaningful line 4.2 h ago (1288/2319 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 145843 last 145843 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2354589 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 100082 last 100082 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-645107 | kv3_hg_v1p3__r838481cd7 | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | postcts_gate_TT | 15.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.7657 last 0.7695 rows 16 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_3_place_gp | 2.0 | overflow best 0.2383 last 0.2383 rows 36 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_4_place_resized | 2.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1699575 | kv3_pv_v4 | 3_3_place_gp | 0.9 | overflow best 0.0981 last 0.0981 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (9642/9642 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-2127805 | ot_s81sl_leaf__t32 | 5_1_grt | 4.3 | last meaningful line 0.7 h ago (292/1302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 8.7 | last meaningful line 0.7 h ago (275/1283 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.4 | last meaningful line 0.8 h ago (45/45 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-4038924 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 3.7 | last meaningful line 3.3 h ago (1514/1514 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-1021193-11256 | 1021193 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1580178-5369 | 1580178 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1823065-15385 | 1823065 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-503791-1800 | 503791 | gen_lint_yosys | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-855456-8482 | 855456 | gen_lint_yosys | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-9476-30604 | 9476 | signoff | 5.9 | last meaningful line 5.8 h ago (3/3 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_2 | tiles_head_r21_native_tiles_t25_2 | drt | 1.7 | last meaningful line 0.0 h ago (792/792 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_3 | tiles_head_r21_native_tiles_t25_3 | drt | 0.0 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (1801/1844 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | tt_setup_repair | 5.5 | repair_TNS best 25308.2 last 25308.2 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | tt_setup_repair | 5.5 | repair_TNS best 62402.7 last 62402.7 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | tt_setup_repair | 4.6 | repair_TNS best 14675.1 last 14675.1 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | tt_setup_repair | 5.5 | repair_TNS best 4670.31 last 4670.31 rows 166 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | tt_setup_repair | 5.5 | repair_TNS best 43253.5 last 43253.5 rows 162 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | hold_gate | 5.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | tt_setup_repair | 5.1 | repair_TNS best 21069.5 last 21069.5 rows 150 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | tt_setup_measure | 5.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.3 h ago (71/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (1167/1167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2960024 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3958 last 0.3958 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-4183927 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 8.2 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 1.3 | last meaningful line 0.3 h ago (10871/10871 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | tt_setup_repair | 4.6 | repair_TNS best 453.603 last 453.603 rows 627 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-1261619 | serdes__t15 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | 5_1_grt | 4.6 | last meaningful line 0.3 h ago (173/173 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 4.9 | last meaningful line 0.2 h ago (288/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 5.7 | drt_violations best 80004 last 80004 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 5.6 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 5.6 | last meaningful line 0.3 h ago (268/269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | 5_2_route | 4.5 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 5.7 | last meaningful line 0.3 h ago (9198/9198 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | tt_setup_repair | 5.2 | repair_TNS best 19695.5 last 19695.5 rows 468 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 5.6 | drt_violations best 72383 last 72383 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | 5_2_route | 5.7 | drt_violations best 57266 last 57266 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | postcts_gate_FF | 5.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 11.4 | drt_violations best 21115 last 21115 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3404876 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 24096.9 last 24096.9 rows 550 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 10.3 | drt_violations best 112539 last 112539 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 20.0 | last meaningful line 0.3 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 13.6 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 7.2 | last meaningful line 4.5 h ago (280/1313 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 7.2 | last meaningful line 4.0 h ago (282/1315 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 7.2 | last meaningful line 4.3 h ago (282/1313 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 7.2 | last meaningful line 4.5 h ago (281/1314 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 7.2 | last meaningful line 2.8 h ago (286/1314 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | abstract_exact | 21.5 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 16.8 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-1162107 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-1237849 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2127241 | kv3_pc_v1 | 3_5_place_dp | 3.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1938745 | kv3_pc_v1 | 3_5_place_dp | 3.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1953841 | kv3_pc_v1 | 3_5_place_dp | 3.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 10.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | abstract_exact | 10.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 11.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | acl-1052746 | acl | - | 0.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | acl-842328 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | acl-884436 | acl | - | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_1_grt | 5.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 4_2_tapbal_grt | 2.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2635702 | acl | loop | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2666400 | acl | - | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2824354 | acl | - | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-3361253 | acl | - | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_acl-1447825 | col_acl | 5_1_grt | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3270087 | kv3_pc_v1 | 1_2_yosys | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 20.2 | repair_TNS best 103982 last 103982 rows 7 | before-window best 107993, window best 103982 | PROGRESS: repair_TNS improved 3.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | tt_setup_repair_grt | 5.4 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 0 last 0 rows 9 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 21.9 | drt_violations best 3 last 3 rows 51 | before-window best 145882, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 13.8 | drt_violations best 488 last 767 rows 30 | before-window best 498, window best 488 | PROGRESS: drt_violations improved 2.0 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 14.2 | drt_violations best 32820 last 32820 rows 4 | before-window best 301390, window best 32820 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 13.8 | drt_violations best 1 last 1 rows 49 | before-window best 46, window best 1 | PROGRESS: drt_violations improved 97.8 % in window |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_1_grt | 5.2 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 7.5 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 7.7 | drt_violations best 4 last 4 rows 43 | before-window best 112687, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 7.7 | drt_violations best 407 last 2611 rows 18 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-4091361 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t13-249432 | serdes__t13 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 22.0 | drt_violations best 28 last 28 rows 46 | before-window best 80, window best 28 | PROGRESS: drt_violations improved 65.0 % in window |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_1_grt | 5.5 | repair_TNS best 0 last 0 rows 52 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

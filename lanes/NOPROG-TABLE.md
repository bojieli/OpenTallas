# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 21:48 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'UNSIGNABLE': 2, 'GRT-LABEL': 33, 'YOUNG': 216, 'NO-DATA': 10, 'KEEP': 8, 'EXCLUDED': 8, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 19.8 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1091244 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-645338 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2817908 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2728752 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | pregrt_ff_hold | 7.8 | repair_TNS best 131017 last 131017 rows 1 | before-window best 131017, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-729878 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2700442 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 12.0 | last meaningful line 8.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 8.5 | grt rounds 2 overflow 5:47588 -> 10:48648 | UNSIGNABLE: GRT overflow flat: overflow 47588 at iteration 5 -> 48648 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | hat_gate_after_FF | 16.6 | last meaningful line 0.0 h ago (36/36 lines) | UNSIGNABLE: 5_1_grt.log latest setup WNS -301.95 ps (< -300, gate TT >= -42); job age 16.6 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-280727 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best 263529 | NO-PROGRESS: repair_TNS best 263529 vs 263529 before window: < 2 % in 2.5 h | CANCELLED |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 20.0 | last meaningful line 10.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 10.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 12.2 | last meaningful line 10.6 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 10.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 12.2 | last meaningful line 10.3 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 12.2 | last meaningful line 11.3 h ago (47/47 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_1_grt | 0.6 | grt rounds 2 overflow 5:16625 -> 10:13186 | GRT-LABEL: DESIGN-FAIL: overflow 13186 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 18.2 | grt rounds 2 overflow 5:49061 -> 10:38244 | GRT-LABEL: DESIGN-FAIL: overflow 38244 at round 10 > 1000 |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 5_1_grt | 6.0 | grt rounds 2 overflow 5:1489 -> 10:1243 | GRT-LABEL: DESIGN-FAIL: overflow 1243 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3596135 | col_h10_r1__t1 | 5_1_grt | 3.2 | grt rounds 4 overflow 5:24473 -> 10:17586 -> 15:15675 -> 20:12652 | GRT-LABEL: DESIGN-FAIL: overflow 17586 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 5.8 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 20.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 3.6 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 11.8 | grt rounds 5 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 15.2 | grt rounds 4 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 12.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 12.2 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 16.0 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 12.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.8 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 8.5 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: overflow 33211 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 13.8 | grt rounds 2 overflow 5:39454 -> 10:40675 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | 5_1_grt | 13.6 | grt rounds 2 overflow 5:37307 -> 10:21589 | GRT-LABEL: DESIGN-FAIL: overflow 21589 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 18.0 | grt rounds 2 overflow 5:49599 -> 10:40165 | GRT-LABEL: DESIGN-FAIL: overflow 40165 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 5.2 | grt rounds 4 overflow 5:5261 -> 10:3290 -> 15:1752 -> 20:1277 | GRT-LABEL: DESIGN-FAIL: overflow 3290 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 5_1_grt | 5.2 | grt rounds 3 overflow 5:35112 -> 10:30094 -> 15:25077 | GRT-LABEL: DESIGN-FAIL: overflow 30094 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 5_1_grt | 5.2 | grt rounds 4 overflow 5:21341 -> 10:8990 -> 15:5176 -> 20:4485 | GRT-LABEL: DESIGN-FAIL: overflow 8990 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:58162 -> 10:21815 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:20452 -> 10:6909 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 5.2 | grt rounds 4 overflow 5:5097 -> 10:1754 -> 15:1010 -> 20:612 | GRT-LABEL: DESIGN-FAIL: overflow 1754 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 5.2 | grt rounds 4 overflow 5:5658 -> 10:2060 -> 15:975 -> 20:592 | GRT-LABEL: DESIGN-FAIL: overflow 2060 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 5.2 | grt rounds 4 overflow 5:5592 -> 10:3333 -> 15:2136 -> 20:2061 | GRT-LABEL: DESIGN-FAIL: overflow 3333 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:4417 -> 10:2225 | GRT-LABEL: DESIGN-FAIL: overflow 2225 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 5.2 | grt rounds 3 overflow 5:31115 -> 10:12530 -> 15:8028 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 2.8 h ago (70/127 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.7 | last meaningful line 0.3 h ago (72/80 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2024570 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2030413 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2002448 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-3427169 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3912774 | col_h9_r1__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2504229 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 102501 last 102501 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 8.0 | drt_violations best 112726 last 112726 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 5_2_route | 7.6 | drt_violations best 94815 last 94815 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_2_route | 8.3 | drt_violations best 106277 last 106277 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2083536 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 232447 last 232447 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-kit-3547875 | kit | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (194/199 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-3606539 | kit | tt_setup_repair | 2.1 | repair_TNS best 90330.5 last 90330.5 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v6n-3476347 | kv3_pv_v6n | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (7985/7985 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair | 2.8 | repair_Violations best 50 last 50 rows 23 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | 5_2_route | 3.6 | drt_violations best 72181 last 72181 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (296/683 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | postcts_gate_TT | 3.3 | last meaningful line 0.1 h ago (44349/44349 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | postcts_gate_FF | 3.2 | last meaningful line -0.0 h ago (24159/24159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 3.3 | repair_TNS best 9463.41 last 9463.41 rows 3 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (1368/1368 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.6 | last meaningful line 4.8 h ago (61/61 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 8.7 | last meaningful line 5.3 h ago (61/61 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 8.6 | last meaningful line 5.3 h ago (61/61 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 8.7 | last meaningful line 5.0 h ago (61/61 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-863785-18610 | 863785 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-863839-3152 | 863839 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1301903 | cbn_q01 | 2_2_floorplan_macro | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | 5_2_route | 6.6 | drt_violations best 61125 last 61125 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.5 h ago (73/77 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 20.2 | last meaningful line 5.5 h ago (1284/2334 lines) | YOUNG: evidence 5.6 h < 6 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-336272 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | hold_after_tt | 11.0 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 4.5 | last meaningful line 0.8 h ago (277/1286 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1e-3281488 | kv3_pv_v1e | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (7506/7506 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-1058694 | kv3_pv_v4n | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 18.0 | last meaningful line 1.8 h ago (286/1296 lines) | YOUNG: evidence 2.4 h < 6 h |  |
| epyc13 | dpkit-kv3_pv_v5-1954633 | kv3_pv_v5 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_c-2562859 | sle_su_c | 3_3_place_gp | 1.4 | overflow best 0.4786 last 0.4786 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-3758795 | sle_su_l1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | 5_2_route | 4.1 | drt_violations best 7773 last 7773 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-1096566 | slice_station__t24 | 6_1_fill | 4.4 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cl16607c7a-3682666 | slw_hc2 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 6_report | 9.5 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2910730 | slw_su_c | 3_3_place_gp | 1.4 | overflow best 0.1966 last 0.1966 rows 43 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-2914725 | slw_su_c | 3_3_place_gp | 1.4 | overflow best 0.1945 last 0.1945 rows 43 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 4.3 h ago (48/48 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | eco2-base-873068 | eco2-base | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-708096-29804 | 708096 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-708124-15868 | 708124 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-715473-32264 | 715473 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | s81-fitonly-kit | s81-fitonly-kit | K1b-sbr | 0.9 | last meaningful line 0.8 h ago (12/12 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | s81-linkclk-kit | s81-linkclk-kit | kit | 1.4 | last meaningful line 1.2 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | 5_2_route | 5.8 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-192755 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (70/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2289857 | col_h10_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 133988 last 133988 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7277/7278 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8322/8322 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 9.7 | last meaningful line 0.4 h ago (1284/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-708576 | col_h9_r1__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-4052287 | col_h9_r1__t1 | tt_setup_repair | 1.1 | repair_TNS best 54570.9 last 54570.9 rows 507 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2641474 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 8.8 | last meaningful line 0.0 h ago (3054/3060 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 9.3 | drt_violations best 85975 last 85975 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6598/6598 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (6180/6180 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | 4_1_cts | 1.6 | repair_Viol best 1539 last 1539 rows 460 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_2_route | 9.5 | drt_violations best 17083 last 17083 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t15__cla2127225-2657490 | serdes__t15 | 5_1_grt | 3.5 | last meaningful line 0.3 h ago (282/1290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | tt_setup_repair | 5.2 | repair_TNS best 9818.99 last 9818.99 rows 1170 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-2318839 | sle_st_a_v1 | 5_2_route | 3.6 | drt_violations best 74062 last 74062 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-3416296 | slice_station__t40 | 5_2_route | 5.8 | drt_violations best 20111 last 20111 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_1_grt | 3.2 | repair_Remaining best 92026 last 92026 rows 189 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | postcts_gate_FF | 5.1 | last meaningful line 0.0 h ago (1367/1367 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3054666 | slice_station__t6 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-162528-15280 | 162528 | 3_5_place_dp | 1.0 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-2725895-11602 | 2725895 | 3_5_place_dp | 1.3 | last meaningful line 1.0 h ago (43/43 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-2725949-3214 | 2725949 | 3_5_place_dp | 1.3 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | postcts_gate_TT | 5.9 | last meaningful line -0.0 h ago (58613/58613 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7111/7111 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-3518346 | col_h9_r1__t1 | tt_setup_repair | 0.9 | repair_TNS best 29427.5 last 29427.5 rows 333 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-514937 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2825254 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3215938 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3214043 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 53619.3 last 53619.3 rows 528 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 7513.41 last 7513.41 rows 251 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2817125 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3107196 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3146232 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-3121497 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2781744 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2938881 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3167168 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-2821399 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (3859/3891 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 349.354 last 349.354 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (3595/3608 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2741998 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-508745 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6732 last 0.6732 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-1479796 | serdes__t1 | tt_setup_repair | 2.0 | repair_Viol best 158 last 158 rows 83 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 5.9 | drt_violations best 27 last 27 rows 20 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 5.9 | drt_violations best 830 last 830 rows 13 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | hat_gate_before_FF | 2.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (241/242 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (1284/1590 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | tt_setup_repair_grt | 2.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 1.6 | last meaningful line 1.0 h ago (1421/1421 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | postcts_gate_FF | 5.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 9.1 | last meaningful line 1.3 h ago (1283/2308 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 11.5 | last meaningful line 3.5 h ago (1283/2316 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | postcts_gate_TT | 5.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | 5_2_route | 9.3 | drt_violations best 428 last 428 rows 6 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.3 h ago (72/80 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | tt_setup_repair | 2.9 | repair_TNS best 11779.9 last 11779.9 rows 73 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | tt_setup_repair | 2.9 | repair_TNS best 68362.1 last 68362.1 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | tt_setup_repair | 2.9 | repair_TNS best 21.176 last 21.176 rows 234 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 16.1 | last meaningful line 0.0 h ago (1279/1279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 11.5 | last meaningful line 0.0 h ago (1152/1152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3686810 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 100082 last 100082 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2950120 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3785132 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | hat_gate_after_FF | 9.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (8709/8709 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-3352805 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-2391633 | kv3_hg_v3 | 3_3_place_gp | 0.6 | overflow best 0.689 last 0.689 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v3-3353572 | kv3_hgi_v3 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__cl9d029624-2767495 | sle_fw_v1 | 3_3_place_gp | 0.5 | overflow best 0.4172 last 0.4172 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-681610 | sle_hc0 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t26-1748422 | slice_station__t26 | 5_3_fillcell | 4.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-base-311273 | eco2-base | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3578959 | acl | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-3727922 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2960365 | col_h10_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4541 last 0.4578 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 11.1 | last meaningful line 2.2 h ago (1288/2307 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2698792 | col_h9_r1__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2354589 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 26997.2 last 26997.2 rows 431 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2825372 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.395 last 0.395 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-3292196 | kv3_hg_v1p4 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-1127609 | kv3_hgi_v5 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2297599 | kv3_pv_v3 | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (11097/11097 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (9515/9515 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-2127805 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 2.3 | repair_TNS best 813374 last 813374 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-serdes__t2-1823478 | serdes__t2 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9369 last 0.9405 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-serdes__t3-790378 | serdes__t3 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | abstract_exact | 20.1 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | pregrt_ff_hold | 6.7 | repair_Violations best 92932 last 92932 rows 15 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-3325332 | slw_su_c | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_1_floorplan | 0.4 | repair_Viol best 9696 last 9696 rows 1243 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 1.7 | last meaningful line 1.3 h ago (1514/1514 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-3405783-1494 | 3405783 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-9476-30604 | 9476 | signoff | 3.9 | last meaningful line 3.8 h ago (3/3 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (1794/1811 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 0.8 h ago (72/78 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 0.8 h ago (73/79 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4158899 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 59430.3 last 59430.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pvc9270d09-4141218 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 0.3 h ago (73/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 1.5 h ago (73/85 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 1.5 h ago (73/85 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 1.3 h ago (72/85 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 0.8 h ago (73/82 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | tt_setup_repair | 3.5 | repair_TNS best 8116.33 last 8116.33 rows 330 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2508735 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 10237.3 last 10237.3 rows 70 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 41951.2 last 41951.2 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1432567 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-583029 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-133511 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 73441.5 last 73441.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-133261 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-134986 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.2 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1647634 | kv3_pv_v3e | 3_5_place_dp | 2.5 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | tt_setup_repair | 2.6 | repair_Viol best 378 last 378 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | postcts_gate_FF | 2.9 | last meaningful line 0.0 h ago (745/745 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 3.7 | last meaningful line 0.3 h ago (155/155 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 3.6 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (282/611 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-725433 | slice_station__t30 | 5_2_route | 3.1 | drt_violations best 184 last 184 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | tt_setup_repair_grt | 2.5 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 3.7 | last meaningful line 0.3 h ago (9075/9075 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (5507/5507 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 3.6 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | 5_2_route | 3.7 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | qc-q4-i13-1201 | qc-q4-i13 | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | qc-q4-i7-1201 | qc-q4-i7 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | acl-396889 | acl | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | acl-397892 | acl | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 77863.2 last 77863.2 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 9.4 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3404876 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.2 h ago (1281/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2788713 | col_h9_r2__t1 | tt_setup_repair | 1.5 | last meaningful line 0.0 h ago (1456/1456 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 14.7 | last meaningful line 1.1 h ago (318/1324 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 18.7 | last meaningful line 1.8 h ago (287/1297 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 11.6 | last meaningful line 0.3 h ago (1287/1288 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 14.9 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 7.8 | last meaningful line 5.1 h ago (49/49 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.3 | last meaningful line 5.6 h ago (49/49 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 8.1 | last meaningful line 5.1 h ago (49/49 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-1643544 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-1830630 | acl | - | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-4065940 | acl | - | 0.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2127241 | kv3_pc_v1 | 3_3_place_gp | 1.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1938745 | kv3_pc_v1 | 3_3_place_gp | 1.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1953841 | kv3_pc_v1 | 3_3_place_gp | 1.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 8.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | 5_2_route | 8.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 9.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | tt_setup_repair | 1.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 4_1_cts | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | eco2-base-1943853 | eco2-base | - | 1.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | acl-3222955 | acl | loop | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | - | 9.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 18.2 | repair_TNS best 143380 last 143380 rows 8 | before-window best 148682, window best 143380 | PROGRESS: repair_TNS improved 3.6 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | pregrt_ff_hold | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 5_1_grt | 3.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 19.9 | drt_violations best 44 last 44 rows 21 | before-window best 145882, window best 44 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 11.8 | drt_violations best 488 last 1383 rows 27 | before-window best 863, window best 488 | PROGRESS: drt_violations improved 43.5 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 12.2 | drt_violations best 101193 last 101193 rows 2 | before-window best 301390, window best 101193 | PROGRESS: drt_violations improved 66.4 % in window |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 11.8 | drt_violations best 1 last 1 rows 49 | before-window best 1559, window best 1 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 5.8 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2925948 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_1_grt | 5.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (13896/13896 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 20.0 | drt_violations best 37 last 37 rows 43 | before-window best 89, window best 37 | PROGRESS: drt_violations improved 58.4 % in window |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | 4_1_cts | 2.6 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 19.5 | drt_violations best 7 last 7 rows 8 | before-window best 115299, window best 7 | PROGRESS: drt_violations improved 100.0 % in window |  |

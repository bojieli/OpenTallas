# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 01:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 16, 'UNSIGNABLE': 3, 'GRT-LABEL': 22, 'YOUNG': 195, 'NO-DATA': 10, 'KEEP': 7, 'EXCLUDED': 16, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 3000.27 last 3000.27 rows 1 | before-window best 3000.27, window best 3000.27 | NO-PROGRESS: repair_TNS best 3000.27 vs 3000.27 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.6 | last meaningful line 8.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 12.7 | last meaningful line 9.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 12.6 | last meaningful line 9.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 12.7 | last meaningful line 9.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 15.8 | drt_violations best 488 last 766 rows 32 | before-window best 488, window best 488 | NO-PROGRESS: drt_violations best 488 vs 488 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (TOOLCRASH decides; neve |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 23.8 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best 172512 | NO-PROGRESS: repair_TNS best 172512 vs 172512 before window: < 2 % in 2.5 h | CANCELLED |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 16.0 | last meaningful line 12.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair_grt | 17.8 | repair_Remaining best 404982 last 404982 rows 42 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -531.84 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:43502 -> 10:44176 | UNSIGNABLE: GRT overflow flat: overflow 43502 at iteration 5 -> 44176 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | tt_setup_repair | 3.5 | last meaningful line 0.0 h ago (889/889 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -859.66 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 14040.2 last 14040.2 rows 1 | before-window best 14040.2, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 23.7 | last meaningful line 14.6 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 14.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 9.1 | last meaningful line 6.2 h ago (282/1320 lines) | NO-PROGRESS: no new non-iteration log line for 6.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 9.2 | last meaningful line 6.5 h ago (281/1321 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.2 | last meaningful line 9.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 12.1 | last meaningful line 9.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 6.1 | grt rounds 2 overflow 5:55270 -> 10:14024 | GRT-LABEL: DESIGN-FAIL: overflow 14024 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 6.8 | grt rounds 2 overflow 5:96655 -> 10:62469 | GRT-LABEL: DESIGN-FAIL: overflow 62469 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 6.2 | grt rounds 4 overflow 5:72475 -> 10:42194 -> 15:25005 -> 20:20438 | GRT-LABEL: DESIGN-FAIL: overflow 42194 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 22.0 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 24.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:50163 -> 10:24095 | GRT-LABEL: DESIGN-FAIL: overflow 24095 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 7.6 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 15.8 | grt rounds 6 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:29718 -> 10:8240 | GRT-LABEL: DESIGN-FAIL: overflow 8240 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 19.2 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 16.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 16.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 16.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 16.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 12.5 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_1_grt | 3.6 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 10.7 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 18.6 | grt rounds 2 overflow 5:48111 -> 10:43461 | GRT-LABEL: DESIGN-FAIL: overflow 43461 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 9.2 | grt rounds 4 overflow 5:58162 -> 10:21815 -> 15:13056 -> 20:12167 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 9.2 | grt rounds 5 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 -> 25:2341 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 9.1 | grt rounds 5 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 -> 25:3282 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-226155 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 137 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | postcts_gate_TT | 7.4 | last meaningful line 0.1 h ago (42025/42025 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-168238 | col_h9_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3589 last 3589 rows 1211 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3944618 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.4308 last 0.4308 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 12.0 | drt_violations best 3 last 3 rows 43 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | abstract_exact | 11.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 6_report | 12.3 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 1 last 1 rows 30 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-3547875 | kit | hat_gate_before_FF | 6.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_1_grt | 4.6 | last meaningful line 0.3 h ago (302/1308 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-4063038 | kv3_hgi_v7 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1328/1328 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | tt_setup_repair | 3.7 | repair_TNS best 391828 last 391828 rows 150 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-452496 | kv3_pv_v3 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-1070108 | serdes__t3 | 3_3_place_gp | 2.1 | overflow best 0.4778 last 0.4778 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-3874296 | sle_sc_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9812 last 0.9812 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | generate_abstract | 7.6 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 5_2_route | 7.3 | drt_violations best 49427 last 49427 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 5_2_route | 7.8 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | postcts_gate_FF | 6.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_3_fillcell | 7.3 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_3_fillcell | 7.2 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 7.3 | last meaningful line 0.1 h ago (752/778 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 8.0 | drt_violations best 28077 last 28077 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-2511019 | slw_hc3 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (423/423 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-col-h9-r0-p2--t1--cl9f71e63d--pvef55eb84-dump-431435 | col-h9-r0-p2--t1--cl9f71e63d--pvef55eb84-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ap-ageom-kw-ot-s81sl-kv-leaf--t5-dump-448655 | ot-s81sl-kv-leaf--t5-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 5_2_route | 10.0 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_FF | 15.0 | last meaningful line 0.3 h ago (2690/2690 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | hat_gate_before_TT | 8.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 1.0 h ago (135/135 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 3.1 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1508627 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.8 h ago (133/133 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 5.4 | last meaningful line 0.8 h ago (12473/12473 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1357216 | kv3_pv_v12e | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 5_3_fillcell | 6.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 5_2_route | 6.8 | drt_violations best 1443 last 1443 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-307611-32573 | 307611 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3163901-8438 | 3163901 | merged_6 | 1.0 | last meaningful line 0.0 h ago (1326/1326 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-437538-13936 | 437538 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-439042-22751 | 439042 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1777745 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 29017 last 29017 rows 219 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 13.5 | drt_violations best 47899 last 47899 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 13.7 | drt_violations best 47756 last 47756 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 15068.3 last 15068.3 rows 33 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-395565 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 5968.75 last 5968.75 rows 288 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-714469 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 96189.3 last 96189.3 rows 207 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-405996 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 33163.2 last 33163.2 rows 319 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 53714.4 last 53714.4 rows 702 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 17991 last 17991 rows 20 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-719025 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 20773.7 last 20773.7 rows 77 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 291 last 291 rows 10 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 21589.8 last 21589.8 rows 182 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 44016.6 last 44016.6 rows 140 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.8 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8339/8339 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v5-4180251 | kv3_hgi_v5 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (306/1313 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-53136 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-4171483 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (79/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v3-680225 | kv3_pc_v3 | 3_4_place_resized | 1.9 | last meaningful line 0.1 h ago (433/433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5431/5431 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | tt_setup_repair | 5.6 | repair_TNS best 23458.2 last 23458.2 rows 318 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5782/5782 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | tt_setup_measure_grt | 9.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | generate_abstract | 7.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 9.1 | drt_violations best 37149 last 37149 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__cla2a78701-1772615 | slw_su_l1 | pregrt_ff_hold | 1.2 | repair_TNS best 43284.6 last 43284.6 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | otc-1318931-26537 | 1318931 | 3_5_place_dp | 1.4 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | so_3571470_ff_69113 | so_3571470_ff_69113 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_3571470_tt_69113 | so_3571470_tt_69113 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 9.7 | last meaningful line 1.0 h ago (272/273 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 9.9 | drt_violations best 7519 last 7519 rows 8 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 9.7 | drt_violations best 106210 last 106210 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 10.2 | last meaningful line 0.5 h ago (1282/1283 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | postcts_gate_FF | 7.6 | last meaningful line 0.0 h ago (454/454 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.7 h ago (1280/1281 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 10.2 | last meaningful line 1.0 h ago (1286/1287 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 104735 last 104735 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 9.2 | last meaningful line 0.7 h ago (1282/1283 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 3_3_place_gp | 2.9 | overflow best 0.6617 last 0.6617 rows 17 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-208397 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.3 h ago (90/90 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 4.7 | last meaningful line 0.2 h ago (9392/9392 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | 5_2_route | 5.9 | last meaningful line 0.2 h ago (254/255 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | abstract_exact | 6.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 7.2 | last meaningful line 0.7 h ago (269/270 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (269/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | 5_2_route | 5.8 | drt_violations best 20402 last 20402 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 5.4 | last meaningful line 4.8 h ago (1421/1421 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 9.9 | drt_violations best 162181 last 162181 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 2.6 h ago (70/123 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 13.1 | last meaningful line 0.0 h ago (3671/3684 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 10.2 | drt_violations best 3 last 3 rows 45 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 9.5 | drt_violations best 3316 last 3316 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | 5_1_grt | 6.9 | last meaningful line 0.2 h ago (1287/2292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 6.9 | last meaningful line 0.8 h ago (1287/2297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 20.1 | drt_violations best 276145 last 276145 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 15.5 | drt_violations best 54262 last 54262 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1556341 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 151248 last 151248 rows 110 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-4091361 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 157537 last 157537 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 13.5 | drt_violations best 154779 last 154779 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1560641 | kv3_hg_v1p3__r81da466fe | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cl2862d491-1923408 | kv3_hgi_v2 | 1_synth | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-880509 | kv3_pc | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-1015979 | kv3_pc | 3_5_place_dp | 1.9 | last meaningful line 0.3 h ago (44/44 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-693721 | kv3_pc_v1 | 3_4_place_resized | 2.1 | last meaningful line 0.1 h ago (390/390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2045372 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.2184 last 0.2323 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1082471 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8516 last 8516 rows 817 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1410802 | kv3_pc_v1 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-949017 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.4 | overflow best 0.5661 last 0.5661 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-504053 | sle_hc0 | 3_3_place_gp | 0.5 | overflow best 0.9248 last 0.9251 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (5984/5984 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3587881 | slw_fw_v1 | 3_3_place_gp | 0.9 | overflow best 0.33 last 0.33 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-528594 | slw_st_b_v1 | 3_3_place_gp | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-3727922 | acl | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 6_report | 10.6 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3070536 | col_h10_r1__t1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 14 last 14 rows 17 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-2936099 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3094 last 0.3094 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 3.3 | last meaningful line 1.2 h ago (130/130 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 3.2 | last meaningful line 1.2 h ago (138/138 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | 1_2_yosys | 3.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 1.2 h ago (128/128 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-248813 | dsdv_slice_c1x_C__t7 | sdc_lint | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-469439 | dsdv_slice_c1x_C__t8 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 3.0 | last meaningful line 1.0 h ago (132/132 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-651796 | dsdv_slice_iq_C__t1 | 3_2_place_iop | 1.3 | last meaningful line -0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3581892 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-1989275 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-148282 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1046392 | kv3_pv_v3 | 3_3_place_gp | 1.1 | overflow best 0.5188 last 0.5188 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8054/8054 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1555501 | kv3_pv_v4e | 3_3_place_gp | 0.9 | overflow best 0.4572 last 0.4572 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7055/7055 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2706161 | ot_s81sl_leaf__t1 | 3_2_place_iop | 0.4 | last meaningful line -0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-2492767 | ot_s81sl_leaf__t10 | 3_3_place_gp | 0.5 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2251341 | ot_s81sl_leaf__t14 | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t4-2368648 | ot_s81sl_leaf__t4 | 3_3_place_gp | 0.6 | overflow best 0.6468 last 0.652 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-3035522 | ot_s81sl_leaf__t62 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9102 last 0.93 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2229858 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.6 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-2757263 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | hat_gate_before_TT | 17.6 | last meaningful line 0.5 h ago (45/45 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | postcts_gate_TT | 3.9 | last meaningful line 0.2 h ago (41470/41470 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 4.4 | last meaningful line 2.8 h ago (45/45 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 5.7 | last meaningful line 5.3 h ago (1514/1514 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | otc-4088409-23551 | 4088409 | gen_lint_yosys | 1.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-4108815-395 | 4108815 | gen_lint_yosys | 1.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | ap-ageom-kw-col-h10-r1--t1--cl95b37463--pve28d14fa-dump-3418151 | col-h10-r1--t1--cl95b37463--pve28d14fa-dump | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 63242.3 last 63242.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-3084764 | col_h10_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3559 last 3559 rows 1181 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 89148.8 last 89148.8 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 6954.72 last 6954.72 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 44364 last 44364 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3186442 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 702 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3239417 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 392 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 80222.7 last 80222.7 rows 246 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (1169/1169 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-3334156 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3239468 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 713 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3333075 | col_h9_r2__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_hg_v1p2-1730396 | kv3_hg_v1p2 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 3.0 | last meaningful line 0.3 h ago (11549/11549 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | pregrt_ff_hold | 6.3 | repair_TNS best 94975.2 last 94975.2 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-serdes__t12-3189529 | serdes__t12 | 3_3_place_gp | 1.4 | overflow best 0.2742 last 0.2742 rows 108 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 6.6 | last meaningful line 0.4 h ago (303/304 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 7.5 | drt_violations best 9238 last 9238 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 7.4 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (279/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 7.4 | drt_violations best 7973 last 7973 rows 3 | YOUNG: evidence 7.4 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | abstract_exact | 7.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-3150585 | slw_su_l1 | 2_1_floorplan | 0.1 | repair_Viol best 1522 last 1522 rows 1200 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 12.3 | drt_violations best 98 last 98 rows 6 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | hat_gate_after_FF | 22.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 21.9 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 9.2 | last meaningful line 4.8 h ago (286/1324 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 18.8 | drt_violations best 11067 last 11067 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-168199 | col_h10_r2__t1 | 2_3_floorplan_tapcell | 0.2 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_1_grt | 6.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-172763 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-3907032 | acl | - | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-3971328 | acl | - | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3202244 | kv3_pc_v1 | 4_1_cts | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2521135 | kv3_pc_v1 | 4_1_cts | 1.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2618543 | kv3_pc_v1 | 4_1_cts | 1.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 12.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 13.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | tt_setup_repair | 2.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_1_grt | 5.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | acl-1643519 | acl | - | 1.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_1_grt | 7.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 4.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-1655064 | acl | - | 0.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2168765 | acl | - | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-698533 | acl | - | 1.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_base-2287125 | col_base | pregrt_ff_hold | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3270087 | kv3_pc_v1 | 3_3_place_gp | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4047668 | kv3_pc_v1 | 3_3_place_gp | 1.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 3_5_place_dp | 3.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v3-288468 | kv3_pc_v3 | 3_3_place_gp | 1.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 22.2 | repair_TNS best 78815.2 last 78815.2 rows 8 | before-window best 82811.9, window best 78815.2 | PROGRESS: repair_TNS improved 4.8 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 23.9 | drt_violations best 3 last 3 rows 55 | before-window best 21904, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1778326 | col_h10_r2__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1297013 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 16.2 | drt_violations best 21358 last 21358 rows 7 | before-window best 301390, window best 21358 | PROGRESS: drt_violations improved 92.9 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 9.5 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 9.7 | drt_violations best 2 last 2 rows 52 | before-window best 112687, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 9.7 | drt_violations best 407 last 481 rows 20 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 15.5 | repair_Remaining best 32605 last 32605 rows 175 | before-window best 206605, window best 32605 | PROGRESS: repair_Remaining improved 84.2 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-694887 | col_h10_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 29 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-935804 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 10.4 | repair_TNS best 0 last 0 rows 877 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 15.1 | last meaningful line 1.4 h ago (2346/3494 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 24.0 | drt_violations best 16 last 16 rows 51 | before-window best 71, window best 16 | PROGRESS: drt_violations improved 77.5 % in window |  |
| intel1 | dpkit-serdes__t15__cla2127225-1261619 | serdes__t15 | 3_5_place_dp | 2.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (9509/9509 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 13.4 | drt_violations best 2 last 2 rows 42 | before-window best 100398, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 15.5 | drt_violations best 69438 last 69438 rows 2 | before-window best 239535, window best 69438 | PROGRESS: drt_violations improved 71.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 9.2 | repair_Remaining best 111286 last 111286 rows 279 | before-window best 389286, window best 111286 | PROGRESS: repair_Remaining improved 71.4 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 9.2 | last meaningful line 6.0 h ago (282/1323 lines) | PROGRESS: log still growing |  |

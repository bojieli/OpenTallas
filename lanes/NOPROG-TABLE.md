# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 18, 'UNSIGNABLE': 5, 'GRT-LABEL': 25, 'YOUNG': 202, 'NO-DATA': 10, 'KEEP': 6, 'EXCLUDED': 17, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 11.6 | last meaningful line 7.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 11.7 | last meaningful line 8.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 11.6 | last meaningful line 8.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 11.7 | last meaningful line 8.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 14.8 | drt_violations best 488 last 767 rows 31 | before-window best 488, window best 488 | NO-PROGRESS: drt_violations best 488 vs 488 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (TOOLCRASH decides; neve |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 22.8 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 100685 last 100685 rows 1 | before-window best 100685, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | tt_setup_repair_grt | 15.2 | repair_Violations best 8252 last 8252 rows 22 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -440.02 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | tt_setup_repair_grt | 15.2 | repair_Viol best 1736 last 1736 rows 33 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -465.54 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 15.0 | last meaningful line 11.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2354589 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 11.3 | grt rounds 2 overflow 5:51379 -> 10:36243 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -407.13 ps (< -300, gate TT >= -42); job age 11 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | tt_setup_repair | 5.2 | last meaningful line 0.0 h ago (89/89 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -328.49 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | pregrt_ff_hold | 2.6 | repair_TNS best 12036.4 last 12036.4 rows 1 | before-window best 12036.4, window best 12036.4 | NO-PROGRESS: repair_TNS best 12036.4 vs 12036.4 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 171204 last 171204 rows 1 | before-window best 171204, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 23.0 | last meaningful line 13.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 13.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3404876 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 5_1_grt | 8.1 | grt rounds 5 overflow 5:35112 -> 10:30094 -> 15:25077 -> 20:21416 -> 25:21233 | UNSIGNABLE: GRT overflow flat: overflow 21416 at iteration 20 -> 21233 at iteration 25: flat | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 15.1 | last meaningful line 13.5 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 10.8 | last meaningful line 8.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.2 | last meaningful line 8.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.1 | last meaningful line 8.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3547875 | kit | 5_1_grt | 5.1 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 5.1 | grt rounds 2 overflow 5:55270 -> 10:14024 | GRT-LABEL: DESIGN-FAIL: overflow 14024 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 5.8 | grt rounds 2 overflow 5:96655 -> 10:62469 | GRT-LABEL: DESIGN-FAIL: overflow 62469 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 5.2 | grt rounds 3 overflow 5:72475 -> 10:42194 -> 15:25005 | GRT-LABEL: DESIGN-FAIL: overflow 42194 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 7.5 | grt rounds 2 overflow 5:22615 -> 10:6397 | GRT-LABEL: DESIGN-FAIL: overflow 6397 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 8.8 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 21.0 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 23.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 6.6 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 14.8 | grt rounds 6 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 18.2 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 15.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 15.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 15.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 15.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 16.8 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 12.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:31450 -> 10:8970 | GRT-LABEL: DESIGN-FAIL: overflow 8970 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 17.6 | grt rounds 2 overflow 5:48111 -> 10:43461 | GRT-LABEL: DESIGN-FAIL: overflow 43461 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 21.6 | grt rounds 2 overflow 5:58755 -> 10:45182 | GRT-LABEL: DESIGN-FAIL: overflow 45182 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 8.2 | grt rounds 4 overflow 5:58162 -> 10:21815 -> 15:13056 -> 20:12167 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 8.2 | grt rounds 4 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 8.1 | grt rounds 5 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 -> 25:3282 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1661755 | cbn_q11 | 3_3_place_gp | 0.8 | overflow best 0.4897 last 0.4916 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2337839 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 17 last 17 rows 16 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | 6_report | 10.6 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-2600944 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.4669 last 0.4721 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 14123 last 14123 rows 3 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | tt_setup_repair_grt | 3.6 | repair_Remaining best 163618 last 163618 rows 59 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v4-1240566 | kv3_hgi_v4 | 3_3_place_gp | 1.0 | overflow best 0.3707 last 0.3707 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Eo-3104307 | kv3_hub_Eo | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (5877/5877 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | postcts_gate_TT | 21.2 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6e-1269936 | kv3_pv_v6e | 3_3_place_gp | 1.0 | overflow best 0.4882 last 0.5017 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-1070108 | serdes__t3 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | generate_abstract | 6.6 | last meaningful line 1.0 h ago (70/70 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (1304/1304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_2_route | 6.3 | drt_violations best 27105 last 27105 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_2_route | 6.2 | drt_violations best 17674 last 17674 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | hat_gate_before_TT | 6.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 7.0 | drt_violations best 28077 last 28077 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-2511019 | slw_hc3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-310067 | slw_su_c | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2214678-14166 | 2214678 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 5_2_route | 9.0 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_FF | 14.0 | last meaningful line 0.1 h ago (1058/1058 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.1 | overflow best 0.3151 last 0.3151 rows 56 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.1 | overflow best 0.2388 last 0.2388 rows 68 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1508627 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 4.4 | repair_Viol best 26660 last 26660 rows 125 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1357216 | kv3_pv_v12e | 3_3_place_gp | 1.1 | overflow best 0.6207 last 0.6207 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v2-1226160 | kv3_pv_v2 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2n-1475378 | kv3_pv_v2n | 3_3_place_gp | 1.0 | overflow best 0.5044 last 0.5044 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5-2815485 | kv3_pv_v5 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (8442/8442 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-3363349 | kv3_pv_v5 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (8149/8149 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2518894 | sle_su_l1 | 3_3_place_gp | 0.4 | overflow best 0.0988 last 0.0988 rows 47 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 5_2_route | 5.8 | drt_violations best 22773 last 22773 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | abstract_exact | 7.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 5_2_route | 5.8 | drt_violations best 14622 last 14622 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1013561-15630 | 1013561 | signoff | 1.3 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | s81-linkfit2-kit | s81-linkfit2-kit | - | 0.9 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1778326 | col_h10_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5225 last 0.5225 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | tt_setup_measure | 4.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 12.5 | drt_violations best 164869 last 164869 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 12.7 | drt_violations best 170569 last 170569 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 105985 last 105985 rows 92 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-395565 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-714469 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-405996 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 146823 last 146823 rows 120 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 109984 last 109984 rows 83 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 32900.6 last 32900.6 rows 167 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-719025 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 178232 last 178232 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1589801 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.349 last 0.349 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 22982 last 22982 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 11.8 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r889141819-110453 | kv3_hg_v1__r889141819 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cle0015330-1313330 | kv3_hgi_v2 | 3_3_place_gp | 0.4 | overflow best 0.1519 last 0.2102 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 3.9 | last meaningful line 1.0 h ago (304/1312 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v5-4180251 | kv3_hgi_v5 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (6633/6633 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 4.3 | last meaningful line 2.0 h ago (309/1319 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-309192 | kv3_pc | 3_3_place_gp | 1.1 | overflow best 0.0987 last 0.0987 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-53136 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.3317 last 0.3317 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-4171483 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.2403 last 0.2403 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v3-680225 | kv3_pc_v3 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8504 last 0.8706 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | tt_setup_repair | 4.6 | repair_TNS best 110004 last 110004 rows 91 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | abstract_exact | 12.5 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_1_grt | 8.2 | last meaningful line 0.2 h ago (1891/1905 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 6.6 | drt_violations best 13874 last 13874 rows 2 | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 8.1 | drt_violations best 37149 last 37149 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__cla2a78701-1772615 | slw_su_l1 | 3_3_place_gp | 0.2 | overflow best 0.3682 last 0.3682 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | otc-1318931-26537 | 1318931 | 3_5_place_dp | 0.4 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | so_1946392_ff_24013 | so_1946392_ff_24013 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_1946392_tt_24013 | so_1946392_tt_24013 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_2031853_ff_2068 | so_2031853_ff_2068 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_2031853_tt_2068 | so_2031853_tt_2068 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | ap-ageom-kw-dsdv-slice-lepe-nh-mus-LP--t1-dump-2086563 | dsdv-slice-lepe-nh-mus-LP--t1-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 8.7 | last meaningful line 0.5 h ago (270/271 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 8.9 | drt_violations best 19127 last 19127 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-41171 | cbn_q01 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 22498.2 last 22498.2 rows 12 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 106210 last 106210 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.5 h ago (1276/1277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 9.2 | last meaningful line 0.7 h ago (1276/1277 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 9.3 | last meaningful line 0.5 h ago (1276/1277 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 9.2 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 104735 last 104735 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.5 h ago (1278/1279 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 3_1_place_gp_skip_io | 1.9 | overflow best 0.9351 last 0.9351 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-208397 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.2402 last 0.2402 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v5-1029712 | kv3_pv_v5 | 3_3_place_gp | 1.0 | overflow best 0.099 last 0.099 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 3.7 | last meaningful line 0.2 h ago (9279/9279 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-3126004 | kv3_pv_v7e | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | 5_2_route | 4.9 | last meaningful line 0.2 h ago (248/249 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 5_2_route | 5.1 | drt_violations best 14953 last 14953 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 6.2 | last meaningful line 0.3 h ago (147/147 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 4.4 | last meaningful line 3.8 h ago (1421/1421 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 8.9 | drt_violations best 162181 last 162181 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 1.6 h ago (70/123 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 12.1 | repair_Remaining best 27069 last 27069 rows 179 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (70/81 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 9.2 | drt_violations best 12836 last 12836 rows 3 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 8.5 | drt_violations best 111383 last 111383 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 50416.4 last 50416.4 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 19.1 | drt_violations best 276145 last 276145 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 14.5 | drt_violations best 179943 last 179943 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | abstract_exact | 10.8 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-4091361 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 31512.7 last 31512.7 rows 314 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 12.5 | drt_violations best 154779 last 154779 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | tt_setup_repair | 5.4 | repair_Viol best 18 last 18 rows 25 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-880509 | kv3_pc | 3_2_place_iop | 1.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-1015979 | kv3_pc | 3_1_place_gp_skip_io | 0.9 | overflow best 0.3127 last 0.3127 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-693721 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.8078 last 0.8078 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2045372 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v7-761647 | kv3_pv_v7 | 3_3_place_gp | 1.0 | overflow best 0.2451 last 0.2451 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t13-249432 | serdes__t13 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | acl-3727922 | acl | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-678332 | acl | loop | 0.3 | repair_Violations best 449 last 449 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 9.6 | drt_violations best 11061 last 11061 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 14.1 | repair_Remaining best 184676 last 184676 rows 87 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 24335.5 last 24335.5 rows 447 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 13825 last 13825 rows 3 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-248813 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-469439 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-651796 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-148282 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 3_4_place_resized | 2.6 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 3_3_place_gp | 2.4 | overflow best 0.1 last 0.1 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1046392 | kv3_pv_v3 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 4_1_cts | 0.4 | repair_Viol best 625 last 625 rows 535 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6503/6503 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | tt_setup_repair_grt | 16.6 | repair_Viol best 382 last 382 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.4 | last meaningful line 1.8 h ago (45/45 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 4.7 | last meaningful line 4.3 h ago (1514/1514 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-1823065-15385 | 1823065 | gen_lint_yosys | 1.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-4088409-23551 | 4088409 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4088526-25052 | 4088526 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-4108815-395 | 4108815 | gen_lint_yosys | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_3 | tiles_head_r21_native_tiles_t25_3 | drt | 1.0 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (46951/46951 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | tt_setup_repair | 6.5 | repair_TNS best 821.467 last 821.467 rows 333 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-1039289 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 89148.8 last 89148.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | tt_setup_repair | 6.5 | repair_TNS best 11110.7 last 11110.7 rows 531 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 6954.72 last 6954.72 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 44364 last 44364 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-243600 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.4566 last 0.4578 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 175691 last 175691 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (3547/3579 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-coll_ft__cla4a25d77-1616916 | coll_ft | 3_3_place_gp | 0.2 | overflow best 0.3329 last 0.3329 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 9.2 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_hg_v1p2-1730396 | kv3_hg_v1p2 | 3_3_place_gp | 0.9 | overflow best 0.6029 last 0.6029 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_hgi-1600728 | kv3_hgi | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 2.3 | last meaningful line 0.3 h ago (11419/11419 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | pregrt_ff_hold | 5.6 | repair_TNS best 6926.18 last 6926.18 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-serdes__t12-3189529 | serdes__t12 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-1261619 | serdes__t15 | 3_3_place_gp | 1.7 | overflow best 0.4542 last 0.4542 rows 87 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 5.9 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 6.7 | drt_violations best 80004 last 80004 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (298/299 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 6.6 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | 5_2_route | 5.5 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 6.6 | drt_violations best 72383 last 72383 rows 1 | YOUNG: evidence 6.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | 6_report | 6.7 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 6.2 | last meaningful line 0.0 h ago (272/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 12.4 | drt_violations best 79 last 79 rows 11 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 112539 last 112539 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 20.9 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 8.2 | last meaningful line 5.5 h ago (280/1317 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 8.2 | last meaningful line 5.0 h ago (282/1319 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 8.1 | last meaningful line 5.2 h ago (282/1316 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 8.2 | last meaningful line 5.5 h ago (281/1318 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 8.2 | last meaningful line 3.7 h ago (286/1319 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 17.8 | drt_violations best 92064 last 92064 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_3259925_ff_6127 | so_3259925_ff_6127 | signoff | 0.6 |  | NO-DATA: empty log |  |
| intel2 | so_3259925_tt_6127 | so_3259925_tt_6127 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_1_grt | 5.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-1667026 | acl | - | 0.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-2102164 | acl | - | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-2849169 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2521135 | kv3_pc_v1 | 4_1_cts | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2618543 | kv3_pc_v1 | 4_1_cts | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 11.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 12.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | acl-1198060 | acl | - | 0.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | acl-1643519 | acl | - | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | acl-1886870 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_1_grt | 6.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | hold_gate | 3.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2824354 | acl | - | 1.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-4157466 | acl | - | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-698533 | acl | - | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_acl-1447825 | col_acl | 5_1_grt | 2.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3270087 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4047668 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 3_3_place_gp | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v3-288468 | kv3_pc_v3 | 2_1_floorplan | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 21.2 | repair_TNS best 84910.4 last 84910.4 rows 12 | before-window best 91194, window best 84910.4 | PROGRESS: repair_TNS improved 6.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_1_grt | 6.4 | repair_TNS best 0 last 0 rows 73 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 0 last 0 rows 23 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 22.9 | drt_violations best 3 last 3 rows 51 | before-window best 145882, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1777745 | col_h10_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1297013 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 15.2 | drt_violations best 23091 last 23091 rows 6 | before-window best 301390, window best 23091 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 14.8 | drt_violations best 1 last 1 rows 49 | before-window best 3, window best 1 | PROGRESS: drt_violations improved 66.7 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 8.5 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.8 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-3796436 | serdes__t1 | 3_5_place_dp | 1.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 8.7 | drt_violations best 4 last 4 rows 46 | before-window best 112687, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 8.7 | drt_violations best 407 last 733 rows 19 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 14.5 | repair_Remaining best 117605 last 117605 rows 90 | before-window best 206605, window best 117605 | PROGRESS: repair_Remaining improved 43.1 % in window |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 9.4 | repair_TNS best 0 last 0 rows 631 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 4_1_cts | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 23.0 | drt_violations best 16 last 16 rows 51 | before-window best 74, window best 16 | PROGRESS: drt_violations improved 78.4 % in window |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 5_1_grt | 2.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | tt_setup_repair | 6.5 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2880567 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (9202/9202 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 14.5 | drt_violations best 69438 last 69438 rows 2 | before-window best 239535, window best 69438 | PROGRESS: drt_violations improved 71.0 % in window |  |

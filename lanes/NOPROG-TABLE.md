# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 22, 'UNSIGNABLE': 1, 'GRT-LABEL': 24, 'NO-DATA': 14, 'YOUNG': 187, 'KEEP': 6, 'EXCLUDED': 4, 'PROGRESS': 44}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 14.9 | last meaningful line 11.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 15.0 | last meaningful line 11.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 14.8 | last meaningful line 11.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 26.0 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 236335 last 236335 rows 1 | before-window best 236335, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1297013 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best 179482 | NO-PROGRESS: repair_TNS best 179482 vs 179482 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 148075 last 148075 rows 1 | before-window best 148075, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 11.8 | repair_Violations best 0 last 0 rows 48 | before-window best 0, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 76863.5 last 76863.5 rows 1 | before-window best 76863.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 7.6 | last meaningful line 7.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-4091361 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 30080 last 30080 rows 1 | before-window best 30080, window best 30080 | NO-PROGRESS: repair_TNS best 30080 vs 30080 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 18.0 | last meaningful line 14.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | tt_setup_repair_grt | 12.9 | last meaningful line 0.0 h ago (57/57 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -379.36 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 7.9 | last meaningful line 7.5 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 92237.7 last 92237.7 rows 1 | before-window best 92237.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 63242.3 last 63242.3 rows 1 | before-window best 63242.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 78661.4 last 78661.4 rows 1 | before-window best 78661.4, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 26.0 | last meaningful line 16.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 16.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 11.4 | last meaningful line 8.5 h ago (282/1326 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 11.4 | last meaningful line 8.7 h ago (281/1328 lines) | NO-PROGRESS: no new non-iteration log line for 8.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.5 | last meaningful line 11.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 14.3 | last meaningful line 11.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:110203 -> 10:2081 | GRT-LABEL: DESIGN-FAIL: overflow 2081 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 8.3 | grt rounds 2 overflow 5:19364 -> 10:14871 | GRT-LABEL: DESIGN-FAIL: overflow 14871 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 10.7 | grt rounds 2 overflow 5:11069 -> 10:6985 | GRT-LABEL: DESIGN-FAIL: overflow 6985 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 26.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 6.9 | grt rounds 2 overflow 5:50163 -> 10:24095 | GRT-LABEL: DESIGN-FAIL: overflow 24095 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 17.8 | grt rounds 6 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 21.2 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:105269 -> 10:3677 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | 5_1_grt | 8.9 | grt rounds 4 overflow 5:110091 -> 10:2122 -> 15:1779 -> 20:1784 | GRT-LABEL: DESIGN-FAIL: overflow 2122 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | 5_1_grt | 8.9 | grt rounds 3 overflow 5:109798 -> 10:2184 -> 15:1850 | GRT-LABEL: DESIGN-FAIL: overflow 2184 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 8.9 | grt rounds 3 overflow 5:109699 -> 10:7970 -> 15:6198 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 8.4 | grt rounds 2 overflow 5:14034 -> 10:4928 | GRT-LABEL: DESIGN-FAIL: overflow 4928 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 18.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 18.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 18.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | 5_1_grt | 1.1 | grt rounds 2 overflow 5:20913 -> 10:15352 | GRT-LABEL: DESIGN-FAIL: overflow 15352 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 18.9 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: overflow 33211 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_1_grt | 5.9 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:21119 -> 10:6456 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 20.9 | grt rounds 2 overflow 5:48111 -> 10:43461 | GRT-LABEL: DESIGN-FAIL: overflow 43461 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 11.4 | grt rounds 6 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 -> 25:2341 -> 30:544 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 11.4 | grt rounds 6 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 -> 25:3282 -> 30:736 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-kv3-hg-v1p3--r8c662a835-dump-4140637 | kv3-hg-v1p3--r8c662a835-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_2_route | 9.6 | drt_violations best 93008 last 93008 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24096.9 last 24096.9 rows 512 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5263/5263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5567/5567 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | postcts_gate_FF | 6.9 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (6167/6167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-1864474 | kv3_pc | 3_3_place_gp | 1.4 | overflow best 0.0988 last 0.0988 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1197906 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | tt_setup_repair | 5.9 | repair_TNS best 55632.1 last 55632.1 rows 811 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-1628954 | kv3_pv_v6n | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-4082745 | kv3_pv_v6ne | rtl_lint_flat | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 9.0 | repair_Viol best 532 last 532 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | abstract_exact | 9.5 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 5_2_route | 10.1 | drt_violations best 5123 last 5123 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_2_route | 9.5 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | abstract_exact | 10.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1732734 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.5 | overflow best 0.7643 last 0.7643 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2822578 | col_h10_r0_p4__t1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3425320 | col_h9_r0_p1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3463536 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8555 last 0.8555 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3517785 | col_h9_r1__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3742645 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3695247 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 799 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 4.5 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-3508153 | eng__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2933/2933 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (12595/12595 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 2.0 | repair_TNS best 550581 last 550581 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-3560815 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (280/1286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-3567069 | ot_s81sl_leaf__t35 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2605614 | ot_s81sl_leaf__t55 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-2425871 | ot_s81sl_leaf__t70 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7475/7475 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2792060 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (564/564 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | tt_setup_repair | 2.2 | repair_TNS best 13023.4 last 13023.4 rows 237 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | tiles_head_r21_native_tiles_t14_12 | tiles_head_r21_native_tiles_t14_12 | drt | 0.1 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t14_18 | tiles_head_r21_native_tiles_t14_18 | drt | 0.1 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | pregrt_ff_hold | 0.9 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (9164/9164 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4821/4821 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4137/4137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4109/4109 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1778326 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 7499.4 last 7499.4 rows 55 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1777745 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 133988 last 133988 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 158106 last 158106 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 133513 last 133513 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-395565 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-714469 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-405996 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-719025 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 43704.7 last 43704.7 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | abstract_exact | 12.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 119199 last 119199 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-coll_ft__cla4a25d77-966029 | coll_ft | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (1566/1597 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 14.8 | drt_violations best 133513 last 133513 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r8dffc461a-935355 | kv3_hg_v1__r8dffc461a | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r8c662a835-719361 | kv3_hg_v1p3__r8c662a835 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | pregrt_ff_hold | 3.2 | repair_TNS best 23674.9 last 23674.9 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | tt_setup_repair | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5007/5007 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-418536 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.2023 last 0.2023 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-228430 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.0995 last 0.0995 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | pregrt_ff_hold | 3.2 | repair_TNS best 1342.55 last 1342.55 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | tt_setup_repair | 7.6 | repair_TNS best 278.989 last 278.989 rows 981 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | 4_1_cts | 1.0 | repair_Viol best 1142 last 1142 rows 245 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 9.6 | last meaningful line 0.8 h ago (275/1284 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | tt_setup_repair | 4.2 | repair_TNS best 17563.6 last 17563.6 rows 953 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | postcts_gate_TT | 11.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 9.2 | drt_violations best 81407 last 81407 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | otc-1929756-13281 | 1929756 | signoff | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-85068-10328 | 85068 | 3_5_place_dp | 1.5 | last meaningful line 1.0 h ago (42/42 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | so_3845360_ff_67889 | so_3845360_ff_67889 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_3845360_tt_67889 | so_3845360_tt_67889 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 11.9 | drt_violations best 89739 last 89739 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 99536 last 99536 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 111560 last 111560 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 104750 last 104750 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 111560 last 111560 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | abstract_exact | 11.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 101163 last 101163 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-573368 | kv3_hgi_v5 | 3_3_place_gp | 0.6 | overflow best 0.2019 last 0.2083 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | tt_setup_repair | 6.9 | repair_TNS best 159.514 last 159.514 rows 450 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | 5_2_route | 8.1 | drt_violations best 16658 last 16658 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 9.5 | last meaningful line 0.5 h ago (279/280 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_2_route | 7.9 | drt_violations best 18140 last 18140 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 11.9 | drt_violations best 94 last 94 rows 6 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 55387.9 last 55387.9 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 15.1 | last meaningful line 1.0 h ago (1285/2311 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 17.5 | last meaningful line 0.0 h ago (1285/1287 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 5514.55 last 5514.55 rows 230 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | merged_gds_drc | 12.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2240761 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2900571 | col_h9_r0_p2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2827667 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 103931 last 103931 rows 101 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2884186 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1935618 | col_h9_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-935804 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 27248.2 last 27248.2 rows 518 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 15.5 | drt_violations best 95 last 95 rows 9 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-954624 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 0.7 | overflow best 0.4428 last 0.4428 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7490/7490 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | pregrt_ff_hold | 0.7 | repair_Violations best 235 last 235 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-693721 | kv3_pc_v1 | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2080947 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2045372 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1082471 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1410802 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | pregrt_ff_hold | 12.4 | repair_TNS best 16979.4 last 16979.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-serdes__t1__clfe1f0815-3063542 | serdes__t1 | tt_setup_repair | 1.6 | repair_Remaining best 71867 last 71867 rows 339 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (6185/6185 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (5427/5427 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | eco2-base-138471 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | acl-3630467 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.5 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 5.5 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 5.2 | last meaningful line 0.2 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 3.4 | overflow best 0.8845 last 0.8845 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3997137 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-248813 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.8525 last 0.8896 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-469439 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 3.6 | overflow best 0.8713 last 0.8901 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 5.3 | last meaningful line 0.0 h ago (433/433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-651796 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3941881 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.5 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3581892 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 2.3 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-1989275 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.9 | last meaningful line 1.3 h ago (147/147 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 2.0 | repair_TNS best 47714.1 last 47714.1 rows 128 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-148282 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 3.8 | overflow best 0.7024 last 0.7024 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-342813 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 1.8 | last meaningful line 1.3 h ago (319/1326 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (10069/10069 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | tt_setup_repair | 3.7 | repair_TNS best 453.603 last 453.603 rows 618 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | tt_setup_repair | 3.6 | repair_TNS best 244.595 last 244.595 rows 610 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-1421868 | ot_s81sl_leaf__t10 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8096/8096 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-2530157 | ot_s81sl_leaf__t24 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t4-1401906 | ot_s81sl_leaf__t4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7407/7407 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1401987 | ot_s81sl_leaf__t74 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7831/7831 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.6 | last meaningful line 5.0 h ago (45/45 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_2_route | 8.7 | drt_violations best 32481 last 32481 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1684033 | col_h10_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 617334 last 617334 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (71/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (982/982 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 9.2 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2581049 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1033 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2744431 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (5170/5170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | selrange | 2.6 |  | NO-DATA: empty log |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3521685 | kv3_pc_v1 | 3_3_place_gp | 2.2 | overflow best 0.0992 last 0.0992 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v12-3630425 | kv3_pv_v12 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (11713/11713 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-844893 | kv3_pv_v3n | 3_3_place_gp | 1.2 | overflow best 0.2063 last 0.2063 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-serdes__t12-1975346 | serdes__t12 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 8.9 | drt_violations best 112687 last 112687 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 9.6 | drt_violations best 20716 last 20716 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | 5_2_route | 8.5 | drt_violations best 17236 last 17236 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | pregrt_ff_hold | 9.7 | repair_TNS best 430190 last 430190 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | hat_gate_before_TT | 9.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5586/5586 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 9.2 | drt_violations best 134995 last 134995 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | so_2601830_ff_97383 | so_2601830_ff_97383 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel1 | so_2601830_tt_97383 | so_2601830_tt_97383 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel1 | so_2743982_ff_21496 | so_2743982_ff_21496 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | so_2743982_tt_21496 | so_2743982_tt_21496 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 113882 last 113882 rows 167 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-2111720 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 32061.2 last 32061.2 rows 35 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (299/301 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1742704 | kv3_pc_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-1273854 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-1713452 | kv3_pc_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6459/6459 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 24.2 | drt_violations best 583212 last 583212 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 11.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 6 h |  |
| intel2 | eco2-base-14875 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_3866083_ff_75318 | so_3866083_ff_75318 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel2 | so_3866083_tt_75318 | so_3866083_tt_75318 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | postcts_gate_TT | 9.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 14.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 15.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 7.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 9.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 6.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-936172 | acl | - | 1.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3270087 | kv3_pc_v1 | 3_5_place_dp | 4.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4047668 | kv3_pc_v1 | 3_5_place_dp | 4.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 24.4 | repair_TNS best 69060.1 last 69060.1 rows 12 | before-window best 74341.5, window best 69060.1 | PROGRESS: repair_TNS improved 7.1 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1650463 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 3 last 3 rows 48 | before-window best 112726, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 1 last 1 rows 47 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 26.2 | drt_violations best 3 last 3 rows 55 | before-window best 18, window best 3 | PROGRESS: drt_violations improved 83.3 % in window |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 18.1 | drt_violations best 488 last 1293 rows 36 | before-window best 488, window best 761 | PROGRESS: drt_violations: falling inside the active iteration (1293 -> 1214) |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 7.6 | last meaningful line 0.0 h ago (13161/13161 lines) | PROGRESS: log still growing |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 15.5 | drt_violations best 9758 last 9758 rows 6 | before-window best 164869, window best 9758 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 15.7 | drt_violations best 7125 last 7125 rows 7 | before-window best 170569, window best 7125 | PROGRESS: drt_violations improved 95.8 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 18.2 | drt_violations best 16835 last 16835 rows 10 | before-window best 101193, window best 16835 | PROGRESS: drt_violations improved 83.4 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 12.2 | drt_violations best 5284 last 5284 rows 13 | before-window best 78856, window best 5284 | PROGRESS: drt_violations improved 93.3 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 11.9 | drt_violations best 0 last 0 rows 28 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 99831 last 99831 rows 1 | before-window best 99831, window best 99831 | PROGRESS: drt_violations: active iteration at 78259 < best completed total 99831 (in-itera |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 11.9 | drt_violations best 2 last 2 rows 52 | before-window best 27, window best 2 | PROGRESS: drt_violations improved 92.6 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 11.9 | drt_violations best 407 last 446 rows 23 | before-window best 830, window best 407 | PROGRESS: drt_violations improved 51.0 % in window |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 11.5 | drt_violations best 0 last 0 rows 44 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 22.1 | drt_violations best 52222 last 52222 rows 3 | before-window best 276145, window best 52222 | PROGRESS: drt_violations improved 81.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 17.5 | drt_violations best 12096 last 12096 rows 5 | before-window best 179943, window best 12096 | PROGRESS: drt_violations improved 93.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-1753557 | col_h9_r2__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t15__cla2127225-1089690 | serdes__t15 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 17.4 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 26.2 | drt_violations best 16 last 16 rows 51 | before-window best 37, window best 16 | PROGRESS: drt_violations improved 56.8 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 9.6 | drt_violations best 92899 last 92899 rows 1 | before-window best 92899, window best 92899 | PROGRESS: drt_violations: active iteration at 30052 < best completed total 92899 (in-itera |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 15.6 | drt_violations best 2 last 2 rows 50 | before-window best 100398, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 17.8 | drt_violations best 3910 last 3910 rows 6 | before-window best 239535, window best 3910 | PROGRESS: drt_violations improved 98.4 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 11.4 | last meaningful line 0.7 h ago (1353/2047 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 11.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |

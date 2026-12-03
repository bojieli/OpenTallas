# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 16, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'NO-DATA': 38, 'YOUNG': 194, 'KEEP': 10, 'EXCLUDED': 1, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 57.7 | repair_TNS best 12903.6 last 12903.6 rows 88 | before-window best 13022.2, window best 12903.6 | NO-PROGRESS: repair_TNS best 12903.6 vs 13022.2 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | tt_setup_repair_grt | 13.5 | last meaningful line 0.0 h ago (735/735 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -752.71 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 30.9 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 41.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 54.5 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 50.8 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1057166 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 107376 last 107376 rows 1 | before-window best 107376, window best 107376 | NO-PROGRESS: repair_TNS best 107376 vs 107376 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 41.2 | last meaningful line 16.6 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 16.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | pregrt_ff_hold | 8.4 | repair_TNS best 157329 last 157329 rows 1 | before-window best 157329, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best 263529 | NO-PROGRESS: repair_TNS best 263529 vs 263529 before window: < 2 % in 2.5 h | CANCELLED |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 26.0 | drt_violations best 572633 last 572633 rows 1 | before-window best 572633, window best 572633 | NO-PROGRESS: drt_violations best 572633 vs 572633 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 44.7 | last meaningful line 18.5 h ago (288/1360 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 44.7 | last meaningful line 37.9 h ago (281/1365 lines) | NO-PROGRESS: no new non-iteration log line for 37.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 44.6 | last meaningful line 37.1 h ago (282/1352 lines) | NO-PROGRESS: no new non-iteration log line for 37.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 47.7 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 47.6 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.4 | last meaningful line 6.3 h ago (87/87 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:23871 -> 10:1786 | GRT-LABEL: DESIGN-FAIL: overflow 1786 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 7.1 | grt rounds 5 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 -> 25:1863 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 22.3 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: overflow 49080 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: overflow 41220 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 51.3 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:2243 -> 10:1968 | GRT-LABEL: DESIGN-FAIL: overflow 1968 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 8.1 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc8 | dpkit-serdes__t14-3023869 | serdes__t14 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:21878 -> 10:9403 | GRT-LABEL: DESIGN-FAIL: overflow 9403 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 11.4 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-kv3-pc--cl254f2e73--r8b421e514-dump-2522227 | kv3-pc--cl254f2e73--r8b421e514-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | postcts_gate_FF | 4.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_Violations best 128 last 128 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6135/6135 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (1276/1276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 240 last 240 rows 10 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 26359 last 26359 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 3949 last 3949 rows 4 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | postcts_gate_FF | 6.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 9.7 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 14644 last 14644 rows 3 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 15.0 | drt_violations best 133059 last 133059 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3766/3766 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | tt_setup_repair | 4.2 | repair_TNS best 9765.49 last 9765.49 rows 1209 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | ot-rb-2397707-1-iter0 | ot-rb-2397707-1-iter0 | iter0 | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pv5b623e07-257808 | col_h10_r0_p4__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3842 last 3842 rows 770 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 163859 last 163859 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | hold_after_tt | 6.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 6_report | 31.9 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | tt_setup_repair | 2.9 | repair_TNS best 8585.51 last 8585.51 rows 127 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (1175/1175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 51895.7 last 51895.7 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-4058858 | col_h9_r0_p5__t1 | 2_2_floorplan_macro | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 7149.63 last 7149.63 rows 269 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-386382 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (1549/1549 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 1.5 | repair_TNS best 255967 last 255967 rows 58 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-181300 | kv3_hg_v1p4 | 1_synth | 0.2 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-83396 | kv3_hg_v1p5 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-1769602 | kv3_hg_v3 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-2103221 | kv3_hg_v3 | 3_4_place_resized | 1.3 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v3-2311410 | kv3_pc_v3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8504 last 0.8607 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v12-131787 | kv3_pv_v12 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (359/359 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (281/1287 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | hat_gate_after_FF | 8.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (6239/6239 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (1323/2089 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | postcts_gate_TT | 3.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3811453-12286 | 3811453 | extract | 2.7 | last meaningful line 2.7 h ago (1/1 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-587150-16296 | 587150 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 76534.5 last 76534.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_2_route | 10.2 | last meaningful line 0.1 h ago (1293/1294 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.1 h ago (1287/1288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_2_route | 7.6 | last meaningful line 0.1 h ago (1288/1289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (1281/2287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 10.2 | drt_violations best 75 last 75 rows 7 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 5_2_route | 5.5 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | postcts_gate_TT | 4.9 | last meaningful line 0.0 h ago (789/789 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.4 | last meaningful line 0.8 h ago (318/1324 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | hat_gate_after_FF | 12.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (12885/12885 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 5.4 | repair_TNS best 33795.5 last 33795.5 rows 270 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | pregrt_ff_hold | 7.2 | repair_TNS best 146682 last 146682 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 12.9 | last meaningful line 2.0 h ago (288/1296 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | pregrt_ff_hold | 10.3 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 5.1 | drt_violations best 132973 last 132973 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 7.9 | last meaningful line 5.0 h ago (86/86 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc2 | otc-1194951-10419 | 1194951 | openroad | 0.3 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-1195897-23770 | 1195897 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | otc-511853-9881 | 511853 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-513534-13456 | 513534 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-514217-1922 | 514217 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-515681-26400 | 515681 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v2__cle0015330-3744149 | kv3_hgi_v2 | 3_3_place_gp | 0.5 | overflow best 0.1519 last 0.2127 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v5-2737111 | kv3_hgi_v5 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 30.7 | last meaningful line 0.7 h ago (296/297 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-1549345 | slice_station__t47 | 5_2_route | 1.9 | drt_violations best 10453 last 10453 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.4 | last meaningful line 5.5 h ago (96/96 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-135776-18958 | 135776 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-144290-6346 | 144290 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-190834-7767 | 190834 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-214797-649 | 214797 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-234639-9134 | 234639 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-234715-29947 | 234715 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-251431-6943 | 251431 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-277988-15852 | 277988 | 8a80c495288b | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-357643-6878 | 357643 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-75496-3172 | 75496 | 8a80c495288b | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-98681-27038 | 98681 | 8a80c495288b | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3386218_ff_63579 | so_3386218_ff_63579 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | so_3386218_tt_63579 | so_3386218_tt_63579 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 0.8 h ago (72/84 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 0.5 h ago (72/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1325855 | col_h10_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.3855 last 0.3855 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 140008 last 140008 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1633463 | col_h9_r1__t1 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 391 last 391 rows 9 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (3479/3505 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 35911.4 last 35911.4 rows 299 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | tt_setup_measure_grt | 5.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 8.4 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (6038/6038 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6333/6333 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (5320/5320 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | eco2-route-480678 | eco2-route | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-547511-4272 | 547511 | openroad | 0.4 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-562383-5860 | 562383 | openroad | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-678369-3511 | 678369 | openroad | 0.3 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-694748-4186 | 694748 | openroad | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1290973_ff_19282 | so_1290973_ff_19282 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_1290973_tt_19282 | so_1290973_tt_19282 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (70/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 42888.4 last 42888.4 rows 77 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1333928 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.5188 last 0.5188 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1306439 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 973 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 5_2_route | 2.6 | last meaningful line 0.1 h ago (254/255 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (309/1315 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_TT | 14.4 | last meaningful line 0.3 h ago (6782/6782 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (10702/10702 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_io_cor_v1-1239632 | kv3_io_cor_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | tt_setup_repair | 1.6 | repair_Viol best 128 last 128 rows 11 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | pregrt_ff_hold | 8.4 | repair_TNS best 116184 last 116184 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-3431584 | kv3_pv_v5n | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3580492 | kv3_pv_v6n | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7920/7921 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6238/6238 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_sys_SD_v1-4118795 | kv3_sys_SD_v1 | postcts_gate_TT | 1.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1307/2035 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | eco2-base-43679 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1060841-3840 | 1060841 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1069386-8928 | 1069386 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1383023-5968 | 1383023 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1383935-20325 | 1383935 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5879/5879 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (282/1290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5716/5716 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_1_grt | 5.3 | repair_Remaining best 93976 last 93976 rows 50 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (6641/6641 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.0 h ago (71/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 16541.2 last 16541.2 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 53751.3 last 53751.3 rows 380 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | tt_setup_repair | 2.6 | repair_TNS best 5762.76 last 5762.76 rows 186 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | tt_setup_repair | 2.9 | repair_TNS best 10685.7 last 10685.7 rows 131 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | tt_setup_repair | 3.2 | repair_TNS best 42224.3 last 42224.3 rows 5 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3969/3970 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | 3_3_place_gp | 1.8 | overflow best 0.0974 last 0.0974 rows 121 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_5_place_dp | 8.0 | last meaningful line 0.3 h ago (161/161 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | pregrt_ff_hold | 3.0 | repair_TNS best 25355.5 last 25355.5 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (102/102 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (11547/11547 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 27.1 | last meaningful line 2.8 h ago (299/1309 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6299/6299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 4_1_cts | 0.3 | repair_Viol best 216 last 216 rows 185 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (11069/11069 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (10889/10890 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (5591/5592 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (5559/5559 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 59.2 |  | NO-DATA: no log found |  |
| intel1 | otc-2019144-25342 | 2019144 | 79cc689fd334 | 0.6 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-2700711-10870 | 2700711 | 79cc689fd334 | 0.4 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-3166445-13476 | 3166445 | 79cc689fd334 | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-3209363-13459 | 3209363 | 79cc689fd334 | 0.1 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_ctl-4092867 | s81leaffp-pg-t75_ctl | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (233/239 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | so_2724873_ff_98476 | so_2724873_ff_98476 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel1 | so_2724873_tt_98476 | so_2724873_tt_98476 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel1 | so_3196176_ff_46 | so_3196176_ff_46 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3196176_tt_46 | so_3196176_tt_46 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3201710_ff_64785 | so_3201710_ff_64785 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3201710_tt_64785 | so_3201710_tt_64785 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3212490_ff_45457 | so_3212490_ff_45457 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3212490_tt_45457 | so_3212490_tt_45457 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3213991_ff_69210 | so_3213991_ff_69210 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3213991_tt_69210 | so_3213991_tt_69210 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3218924_ff_6238 | so_3218924_ff_6238 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3218924_tt_6238 | so_3218924_tt_6238 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3235407_ff_82425 | so_3235407_ff_82425 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3235407_tt_82425 | so_3235407_tt_82425 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | so_3328270_ff_73057 | so_3328270_ff_73057 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3328270_tt_73057 | so_3328270_tt_73057 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3328369_ff_6126 | so_3328369_ff_6126 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3328369_tt_6126 | so_3328369_tt_6126 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339739_ff_11446 | so_3339739_ff_11446 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339739_tt_11446 | so_3339739_tt_11446 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339765_ff_48337 | so_3339765_ff_48337 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339765_tt_48337 | so_3339765_tt_48337 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339792_ff_73804 | so_3339792_ff_73804 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3339792_tt_73804 | so_3339792_tt_73804 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3342894_ff_95263 | so_3342894_ff_95263 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | so_3342894_tt_95263 | so_3342894_tt_95263 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3184563 | col_h10_r1__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 92133 last 92133 rows 124 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-465200 | kv3_hg_v1__r889141819 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3859896 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (536/536 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p4-1597292 | kv3_hg_v1p4 | 3_3_place_gp | 0.6 | overflow best 0.588 last 0.588 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-236455 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.26 last 0.26 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-644596 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.7481 last 0.7558 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 6.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | pregrt_ff_hold | 2.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-4117845-24057 | 4117845 | shorts | 2.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-4118238-1874 | 4118238 | shorts | 2.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 37.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | tt_setup_repair | 2.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_1_grt | 8.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 6.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 7.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_1_grt | 1.0 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 31.5 | drt_violations best 1292 last 1292 rows 16 | before-window best 184221, window best 1292 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 20.3 | drt_violations best 3371 last 3643 rows 21 | before-window best 3650, window best 3371 | PROGRESS: drt_violations improved 7.6 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_1_grt | 1.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_1_grt | 5.1 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 26.7 | drt_violations best 95464 last 95464 rows 7 | before-window best 106385, window best 95464 | PROGRESS: drt_violations improved 10.3 % in window |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 13.0 | drt_violations best 30728 last 30728 rows 2 | before-window best 175581, window best 30728 | PROGRESS: drt_violations improved 82.5 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 31.1 | drt_violations best 21968 last 21968 rows 5 | before-window best 362482, window best 21968 | PROGRESS: drt_violations improved 93.9 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-native59-1304456 | native59 | tt_setup_repair | 3.1 | repair_TNS best 0 last 0 rows 185 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_1_grt | 2.4 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 50.6 | drt_violations best 114 last 114 rows 29 | before-window best 7479, window best 114 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 8.3 | drt_violations best 5978 last 5978 rows 11 | before-window best 164869, window best 5978 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 22.1 | drt_violations best 6520 last 8181 rows 20 | before-window best 7239, window best 6520 | PROGRESS: drt_violations improved 9.9 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 7.7 | drt_violations best 145095 last 145095 rows 2 | before-window best 261083, window best 145095 | PROGRESS: drt_violations improved 44.4 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 29.9 | drt_violations best 2144 last 4465 rows 19 | before-window best 3181, window best 2144 | PROGRESS: drt_violations improved 32.6 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 34.4 | drt_violations best 182063 last 182063 rows 4 | before-window best 298437, window best 182063 | PROGRESS: drt_violations improved 39.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 44.7 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8031) |  |

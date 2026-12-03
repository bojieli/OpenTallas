# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 18, 'GRT-STUCK': 1, 'GRT-LABEL': 15, 'YOUNG': 188, 'NO-DATA': 16, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 151396 last 151396 rows 1 | before-window best 151396, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 97653.3 last 97653.3 rows 1 | before-window best 97653.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 133539 last 133539 rows 1 | before-window best 133539, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 20.7 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 30.4 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 40.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 54.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 50.5 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 40.7 | last meaningful line 16.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 16.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 157329 last 157329 rows 1 | before-window best 157329, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best 263529 | NO-PROGRESS: repair_TNS best 263529 vs 263529 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 44.2 | last meaningful line 18.0 h ago (288/1359 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 44.2 | last meaningful line 37.5 h ago (281/1365 lines) | NO-PROGRESS: no new non-iteration log line for 37.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 44.1 | last meaningful line 36.7 h ago (282/1352 lines) | NO-PROGRESS: no new non-iteration log line for 36.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 47.2 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 47.1 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:23871 -> 10:1786 | GRT-LABEL: DESIGN-FAIL: overflow 1786 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 12.8 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 6.3 | grt rounds 4 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 21.5 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: overflow 49080 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 12.1 | grt rounds 2 overflow 5:90652 -> 10:82833 | GRT-LABEL: DESIGN-FAIL: overflow 82833 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 9.3 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 50.6 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:2243 -> 10:1968 | GRT-LABEL: DESIGN-FAIL: overflow 1968 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 7.9 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 10.9 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (1808/1808 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_2_route | 10.0 | drt_violations best 17169 last 17169 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-1453060 | col_h9_r0_p4__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (3443/3468 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 8.3 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 22061 last 22061 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 14.2 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 6.3 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2227/2228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (5728/5728 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | ot-rb-1650749-0-digest | ot-rb-1650749-0-digest | digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 163859 last 163859 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (3425/3451 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 6_report | 31.4 | last meaningful line 0.2 h ago (140/140 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 51895.7 last 51895.7 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 51206.5 last 51206.5 rows 609 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_2_route | 8.6 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7579/7579 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-1769602 | kv3_hg_v3 | 3_3_place_gp | 0.9 | overflow best 0.0996 last 0.0996 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-2103221 | kv3_hg_v3 | 3_2_place_iop | 0.8 | last meaningful line 0.1 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v3-2311410 | kv3_pc_v3 | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (1353/1353 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 2.9 | repair_Violations best 795 last 795 rows 66 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-56068 | ot_s81sl_leaf__t60 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (281/1288 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_1_grt | 7.6 | last meaningful line 0.3 h ago (2192/2224 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (5900/5900 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6179/6179 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | hat_gate_before_FF | 2.7 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_1_grt | 3.1 | last meaningful line 0.3 h ago (2109/2152 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3811453-12286 | 3811453 | extract | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 76534.5 last 76534.5 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_2_route | 9.5 | last meaningful line 0.1 h ago (1283/1284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1277/1278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | postcts_gate_FF | 7.1 | last meaningful line 0.0 h ago (30605/30605 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 20704 last 20704 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (1281/2291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 5_2_route | 4.7 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_1_grt | 4.2 | last meaningful line 0.2 h ago (299/1305 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (318/319 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 4.6 | last meaningful line 0.3 h ago (12859/12859 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 4.6 | repair_TNS best 100261 last 100261 rows 104 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | pregrt_ff_hold | 6.4 | repair_TNS best 146682 last 146682 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 12.1 | last meaningful line 1.3 h ago (288/1295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 9.5 | repair_TNS best 61.638 last 61.638 rows 869 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 12.2 | drt_violations best 175581 last 175581 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 7.1 | last meaningful line 4.3 h ago (86/86 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | otc-1908685-770 | 1908685 | openroad | 0.8 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-2016775-14296 | 2016775 | openroad | 0.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2461531-20732 | 2461531 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | otc-2528007-3860 | 2528007 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | otc-3847558-21128 | 3847558 | openroad | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-4029111-22877 | 4029111 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | so_3958089_ff_7196 | so_3958089_ff_7196 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_3958089_tt_7196 | so_3958089_tt_7196 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_4000553_ff_95995 | so_4000553_ff_95995 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_4000553_tt_95995 | so_4000553_tt_95995 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_hgi_v2__cle0015330-3744149 | kv3_hgi_v2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-2737111 | kv3_hgi_v5 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 30.2 | last meaningful line 1.2 h ago (294/295 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-1549345 | slice_station__t47 | 5_2_route | 1.4 | last meaningful line 0.0 h ago (249/250 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.9 | last meaningful line 5.0 h ago (96/96 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | otc-3572509-15550 | 3572509 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3583056-16974 | 3583056 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3611873-9887 | 3611873 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3618759-31518 | 3618759 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3641356-15813 | 3641356 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3659322-10362 | 3659322 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3686461-19468 | 3686461 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3686805-5868 | 3686805 | 0a27191f37d3 | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3708668-23134 | 3708668 | 0a27191f37d3 | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3783030-2167 | 3783030 | 0a27191f37d3 | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3386218_ff_63579 | so_3386218_ff_63579 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | so_3386218_tt_63579 | so_3386218_tt_63579 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.3 h ago (72/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 140008 last 140008 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 2193 last 2193 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | tt_setup_repair_grt | 6.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (3490/3522 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 8.9 | last meaningful line 0.1 h ago (1282/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 93994.7 last 93994.7 rows 108 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (3475/3490 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-3023869 | serdes__t14 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (279/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (5972/5972 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (1319/2033 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6266/6266 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | abstract_exact | 6.0 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (5298/5298 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | eco2-route-480678 | eco2-route | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-291044-14285 | 291044 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-547511-4272 | 547511 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-562383-5860 | 562383 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-678369-3511 | 678369 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-694748-4186 | 694748 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-778134-24652 | 778134 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1057166 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 2.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7619/7619 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | postcts_gate_TT | 7.2 | last meaningful line -0.0 h ago (33674/33674 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 61979.1 last 61979.1 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 38716.3 last 38716.3 rows 14 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | postcts_gate_FF | 2.1 | last meaningful line -0.0 h ago (980/980 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (309/311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_TT | 13.9 | last meaningful line 0.2 h ago (6773/6773 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (10314/10314 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | tt_setup_repair | 1.1 | repair_TNS best 3714.65 last 3714.65 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | pregrt_ff_hold | 7.9 | repair_TNS best 116184 last 116184 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v5n-3431584 | kv3_pv_v5n | 3_3_place_gp | 1.1 | overflow best 0.0988 last 0.0988 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3580492 | kv3_pv_v6n | 4_1_cts | 1.0 | repair_Viol best 3240 last 3240 rows 599 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (5799/5799 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_sys_SD_v1-4118795 | kv3_sys_SD_v1 | tt_setup_repair_grt | 0.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 7.2 | drt_violations best 145095 last 145095 rows 2 | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | hat_gate_before_FF | 2.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-base-43679 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-424892-19795 | 424892 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-428214-28939 | 428214 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-440619-3844 | 440619 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-440620-25444 | 440620 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-441593-11816 | 441593 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-443486-22626 | 443486 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-564317-30289 | 564317 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-625047-23659 | 625047 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-625048-11471 | 625048 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-627965-7244 | 627965 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-630962-28258 | 630962 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-635716-30451 | 635716 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (282/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5588/5589 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (6412/6412 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (7062/7062 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7233/7233 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 68689.5 last 68689.5 rows 285 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (71/92 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 27354.3 last 27354.3 rows 26 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | tt_setup_repair | 2.6 | repair_TNS best 37326.3 last 37326.3 rows 18 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | tt_setup_repair | 2.9 | repair_TNS best 44014.8 last 44014.8 rows 588 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | 3_3_place_gp | 1.5 | overflow best 0.2043 last 0.2416 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_5_place_dp | 7.7 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-2894505 | kv3_pc_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | pregrt_ff_hold | 2.8 | repair_TNS best 464.261 last 464.261 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (99/99 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 2.9 | last meaningful line 0.3 h ago (11533/11533 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 26.8 | last meaningful line 2.5 h ago (299/1308 lines) | YOUNG: evidence 3.4 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6271/6271 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | postplace_setup | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (10936/10936 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 4.3 | repair_Viol best 4021 last 4021 rows 1136 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 2.8 | last meaningful line 0.2 h ago (5396/5396 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | pregrt_ff_hold | 2.7 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5405/5406 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 59.0 |  | NO-DATA: no log found |  |
| intel1 | otc-1772651-6228 | 1772651 | 44c8f27e422f | 0.4 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | otc-2019144-25342 | 2019144 | 44c8f27e422f | 0.4 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | otc-2700711-10870 | 2700711 | 44c8f27e422f | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-3974651-28380 | 3974651 | 44c8f27e422f | 0.8 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_ctl-4092867 | s81leaffp-pg-t75_ctl | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (233/239 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | so_2724873_ff_98476 | so_2724873_ff_98476 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel1 | so_2724873_tt_98476 | so_2724873_tt_98476 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3184563 | col_h10_r1__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_2_route | 9.9 | drt_violations best 172 last 172 rows 17 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.1 h ago (1288/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-468112 | kv3_hg | 3_3_place_gp | 0.6 | overflow best 0.2052 last 0.2052 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-465200 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.6 | overflow best 0.5527 last 0.5527 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p4-1597292 | kv3_hg_v1p4 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3535763 | kv3_pc | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-236455 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8334 last 0.8784 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-644596 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 8.9 | last meaningful line 5.8 h ago (87/87 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 6.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 4_2_tapbal_grt | 1.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-4117845-24057 | 4117845 | merged_30 | 2.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-4118238-1874 | 4118238 | merged_18 | 2.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 36.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | tt_setup_repair | 2.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_1_grt | 8.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 6.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 7.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 56.9 | repair_TNS best 13031.6 last 13031.6 rows 100 | before-window best 13519.7, window best 13031.6 | PROGRESS: repair_TNS improved 3.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 31.0 | drt_violations best 2241 last 2241 rows 14 | before-window best 184221, window best 2241 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.6 | repair_Violations best 2648 last 2648 rows 13 | before-window best 88767, window best 2648 | PROGRESS: repair_Violations improved 97.0 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_Violations best 0 last 0 rows 24 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 19.8 | drt_violations best 3371 last 3643 rows 21 | before-window best 4141, window best 3371 | PROGRESS: drt_violations improved 18.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 3453 last 3453 rows 23 | before-window best 11742, window best 3453 | PROGRESS: drt_violations improved 70.6 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 26.0 | drt_violations best 95464 last 95464 rows 7 | before-window best 144140, window best 95464 | PROGRESS: drt_violations improved 33.8 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 30.8 | drt_violations best 27207 last 27207 rows 4 | before-window best 362482, window best 27207 | PROGRESS: drt_violations improved 92.5 % in window |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_1_grt | 6.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-native59-1304456 | native59 | tt_setup_repair | 2.9 | repair_TNS best 0 last 0 rows 117 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 50.1 | drt_violations best 177 last 718 rows 26 | before-window best 12752, window best 177 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 7.8 | drt_violations best 5978 last 5978 rows 11 | before-window best 164869, window best 5978 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 21.6 | drt_violations best 6520 last 10134 rows 19 | before-window best 7239, window best 6520 | PROGRESS: drt_violations improved 9.9 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_1_grt | 5.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 25.8 | last meaningful line 1.2 h ago (309/310 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 29.7 | drt_violations best 2144 last 4465 rows 19 | before-window best 3181, window best 2144 | PROGRESS: drt_violations improved 32.6 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 33.9 | drt_violations best 182063 last 182063 rows 4 | before-window best 298437, window best 182063 | PROGRESS: drt_violations improved 39.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 44.2 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8031) |  |

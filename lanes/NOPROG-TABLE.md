# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 12, 'YOUNG': 195, 'NO-DATA': 11, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 28}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 22.4 | grt rounds 2 overflow 5:63495 -> 10:43361 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -408.34 ps (< -300, gate TT >= -42); job age 22 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 97653.3 last 97653.3 rows 1 | before-window best 97653.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 133539 last 133539 rows 1 | before-window best 133539, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 2378.16 last 2378.16 rows 1 | before-window best 2378.16, window best 2378.16 | NO-PROGRESS: repair_TNS best 2378.16 vs 2378.16 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 20.4 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 29.9 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 40.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 53.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 50.0 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3809684 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 54758.7 last 54758.7 rows 1 | before-window best 54758.7, window best 54758.7 | NO-PROGRESS: repair_TNS best 54758.7 vs 54758.7 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 40.2 | last meaningful line 15.6 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 15.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 43.7 | last meaningful line 17.5 h ago (288/1358 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 43.7 | last meaningful line 37.1 h ago (281/1364 lines) | NO-PROGRESS: no new non-iteration log line for 37.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 43.6 | last meaningful line 36.3 h ago (282/1351 lines) | NO-PROGRESS: no new non-iteration log line for 36.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 46.7 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 46.6 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 12.3 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 5.8 | grt rounds 4 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 21.3 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: overflow 49080 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 11.9 | grt rounds 2 overflow 5:90652 -> 10:82833 | GRT-LABEL: DESIGN-FAIL: overflow 82833 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 50.3 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 7.4 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 10.4 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (2318/3325 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_2_route | 9.5 | drt_violations best 74577 last 74577 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 151396 last 151396 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (3405/3437 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 8.4 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 13.7 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 5.8 | last meaningful line 0.5 h ago (292/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (5510/5510 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-102605-17928 | 102605 | signoff | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-842955-2288 | 842955 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-920584-19891 | 920584 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 233.728 last 233.728 rows 88 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 6_report | 30.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.1 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 51895.7 last 51895.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 2039.4 last 2039.4 rows 216 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 10958.8 last 10958.8 rows 56 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 125777 last 125777 rows 168 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 22887.9 last 22887.9 rows 4 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 10950.8 last 10950.8 rows 128 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.0 h ago (1280/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7196/7197 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-1769602 | kv3_hg_v3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7263 last 0.7263 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-2103221 | kv3_hg_v3 | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v3-2311410 | kv3_pc_v3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (537/537 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 2.4 | repair_TNS best 648669 last 648669 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-56068 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 3.5 | repair_Violations best 272 last 272 rows 53 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (2192/2207 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5859/5859 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5799/5799 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (2144/2194 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1624395-26348 | 1624395 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1912144-9313 | 1912144 | openroad | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1974349-10558 | 1974349 | openroad | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2095196-1767 | 2095196 | openroad | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3811453-12286 | 3811453 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | tt_setup_repair | 4.4 | repair_TNS best 554.495 last 554.495 rows 204 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_2_route | 9.2 | last meaningful line 0.0 h ago (1279/1280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.0 h ago (1274/1274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | hat_gate_after_FF | 6.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 99934 last 99934 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | postcts_gate_FF | 4.5 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-1747880 | hd_spn_end | abstract_exact | 4.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (12859/12859 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 4.4 | repair_TNS best 133504 last 133504 rows 63 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | pregrt_ff_hold | 6.2 | repair_TNS best 146682 last 146682 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 11.9 | last meaningful line 1.0 h ago (288/1294 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 9.3 | repair_TNS best 61.638 last 61.638 rows 813 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 12.0 | drt_violations best 175581 last 175581 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | abstract_exact | 6.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 6.9 | last meaningful line 4.0 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | otc-1656714-22896 | 1656714 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | otc-1787934-19473 | 1787934 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | otc-1908685-770 | 1908685 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2016775-14296 | 2016775 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2461531-20732 | 2461531 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | otc-2528007-3860 | 2528007 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2486319 | col_h9_r1__t1 | 3_5_place_dp | 0.2 | repair_Violations best 222630 last 222630 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v5-2737111 | kv3_hgi_v5 | 2_1_floorplan | 0.1 | repair_Viol best 1096 last 1096 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 29.7 | last meaningful line 1.5 h ago (292/293 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | abstract_exact | 20.8 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-1549345 | slice_station__t47 | hat_gate_after_TT | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 7.4 | last meaningful line 4.5 h ago (96/96 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | otc-2676086-23525 | 2676086 | 36ceb1077faf | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2694747-19984 | 2694747 | 36ceb1077faf | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2710380-19388 | 2710380 | 36ceb1077faf | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2760705-32330 | 2760705 | 36ceb1077faf | 0.1 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2784034-20383 | 2784034 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2786837-7303 | 2786837 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2803842-24140 | 2803842 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2813329-25643 | 2813329 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2819381-19986 | 2819381 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2826846-1026 | 2826846 | 36ceb1077faf | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | pregrt_ff_hold | 1.8 | repair_Violations best 1103 last 1103 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (10981/10981 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 17146.2 last 17146.2 rows 431 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 21649 last 21649 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (2318/3327 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 8.4 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (1282/2289 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3708039 | kv3_pc_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | tt_setup_repair | 2.4 | repair_Viol best 745 last 745 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-3023869 | serdes__t14 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5864/5864 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | postplace_setup | 1.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (6163/6163 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 6_report | 5.5 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5168/5168 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | eco2-route-480678 | eco2-route | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3807727-0-iter0 | ot-rb-3807727-0-iter0 | iter0 | 0.0 | last meaningful line -0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2937119-7260 | 2937119 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3000668-24950 | 3000668 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3165259-24153 | 3165259 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3234999-28879 | 3234999 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3276198-30782 | 3276198 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3317520-9147 | 3317520 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3448221-2561 | 3448221 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3672041-9740 | 3672041 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3686945-726 | 3686945 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3796376-30237 | 3796376 | iter0 | 0.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1057166 | col_h10_r0_p4__t1 | tt_setup_repair | 1.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (1042/1042 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3624459 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.5 | overflow best 0.4105 last 0.4125 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_1_grt | 6.7 | last meaningful line 0.1 h ago (2316/3362 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 67758 last 67758 rows 273 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (259/1310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 2.1 | last meaningful line 1.0 h ago (301/1310 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | pregrt_ff_hold | 1.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_TT | 13.4 | last meaningful line 0.2 h ago (3451/3451 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (10280/10280 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5565/5565 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | pregrt_ff_hold | 7.4 | repair_TNS best 116184 last 116184 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5n-3431584 | kv3_pv_v5n | 3_1_place_gp_skip_io | 0.6 | overflow best 0.3907 last 0.3907 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3580492 | kv3_pv_v6n | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5262/5262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_sys_SD_v1-4118795 | kv3_sys_SD_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2070/2070 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 6.7 | drt_violations best 261083 last 261083 rows 1 | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc9 | eco2-base-43679 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1195-31720 | 1195 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1196-15136 | 1196 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3838650-22313 | 3838650 | openroad | 0.4 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-4020557-24163 | 4020557 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4020618-27653 | 4020618 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4021098-32210 | 4021098 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4102559-19294 | 4102559 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4103512-30753 | 4103512 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4106341-16364 | 4106341 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4109092-26188 | 4109092 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4146149-10718 | 4146149 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (6209/6210 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.7 | repair_TNS best 157329 last 157329 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6734/6734 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6920/6920 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 128844 last 128844 rows 133 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 2.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 41447.1 last 41447.1 rows 331 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | tt_setup_repair | 2.5 | repair_TNS best 1971.18 last 1971.18 rows 11 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | tt_setup_repair | 2.1 | repair_TNS best 45838.4 last 45838.4 rows 475 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 15214 last 15214 rows 53 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 59345.4 last 59345.4 rows 314 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | 3_1_place_gp_skip_io | 1.0 | overflow best 0.745 last 0.745 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_5_place_dp | 7.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (11506/11506 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 26.3 | last meaningful line 2.0 h ago (299/1307 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (6158/6158 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (8308/8308 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | abstract_exact | 16.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (6483/6483 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 7.7 | last meaningful line 4.0 h ago (86/86 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 58.5 |  | NO-DATA: no log found |  |
| intel1 | otc-1857998-32701 | 1857998 | 8b520bfc6117 | 0.7 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | otc-2848817-24005 | 2848817 | 8b520bfc6117 | 0.5 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | otc-3323167-24883 | 3323167 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | otc-3974651-28380 | 3974651 | 8b520bfc6117 | 0.3 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-70505-26899 | 70505 | 8b520bfc6117 | 1.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_court-2306314 | s81leaffp-pg-t75_court | 5_1_grt | 2.1 | last meaningful line 1.3 h ago (232/242 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_ctl-4092867 | s81leaffp-pg-t75_ctl | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (233/236 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3184563 | col_h10_r1__t1 | tt_setup_repair | 1.0 | repair_TNS best 100.726 last 100.726 rows 52 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (71/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 17291 last 17291 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-468112 | kv3_hg | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-465200 | kv3_hg_v1__r889141819 | 2_1_floorplan | 0.1 | repair_Viol best 430 last 430 rows 359 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3535763 | kv3_pc | 3_3_place_gp | 0.8 | overflow best 0.6568 last 0.6568 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-236455 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8517 last 8517 rows 514 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-644596 | kv3_pc_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 8.4 | last meaningful line 5.3 h ago (87/87 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 5.5 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 4_2_tapbal_grt | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-4117845-24057 | 4117845 | macros_only_12 | 1.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-4118238-1874 | 4118238 | deck_pin | 1.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 36.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | tt_setup_repair | 1.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_1_grt | 7.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 6.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 6.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_1_grt | 2.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 56.4 | repair_TNS best 13148.4 last 13148.4 rows 94 | before-window best 13519.7, window best 13148.4 | PROGRESS: repair_TNS improved 2.7 % in window |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 30.5 | drt_violations best 3063 last 3063 rows 13 | before-window best 184221, window best 3063 | PROGRESS: drt_violations improved 98.3 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | tt_setup_repair | 3.6 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 19.3 | drt_violations best 3371 last 4207 rows 20 | before-window best 4141, window best 3371 | PROGRESS: drt_violations improved 18.6 % in window |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 21.2 | drt_violations best 3456 last 3456 rows 22 | before-window best 12674, window best 3456 | PROGRESS: drt_violations improved 72.7 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 25.7 | drt_violations best 95464 last 95464 rows 7 | before-window best 144140, window best 95464 | PROGRESS: drt_violations improved 33.8 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 30.3 | drt_violations best 77759 last 77759 rows 3 | before-window best 362482, window best 77759 | PROGRESS: drt_violations improved 78.5 % in window |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_1_grt | 5.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | tt_setup_repair_grt | 5.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 49.6 | drt_violations best 177 last 177 rows 25 | before-window best 12752, window best 177 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 7.3 | drt_violations best 7523 last 7523 rows 10 | before-window best 164869, window best 7523 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 21.1 | drt_violations best 6520 last 10134 rows 19 | before-window best 7595, window best 6520 | PROGRESS: drt_violations improved 14.2 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | tt_setup_repair | 2.3 | repair_TNS best 0 last 0 rows 179 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 25.3 | last meaningful line 1.5 h ago (307/308 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 29.2 | drt_violations best 2144 last 4465 rows 19 | before-window best 3575, window best 2144 | PROGRESS: drt_violations improved 40.0 % in window |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 33.4 | drt_violations best 182063 last 182063 rows 4 | before-window best 298437, window best 182063 | PROGRESS: drt_violations improved 39.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 43.7 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8511) |  |

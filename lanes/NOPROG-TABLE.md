# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 11:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'GRT-LABEL': 13, 'YOUNG': 195, 'NO-DATA': 12, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 22.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -408.34 ps (< -300, gate TT >= -42); job age 22 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | pregrt_ff_hold | 7.2 | repair_TNS best 52237.5 last 52237.5 rows 1 | before-window best 52237.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 29.2 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 39.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 53.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 49.3 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2793890 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 148075 last 148075 rows 1 | before-window best 148075, window best 148075 | NO-PROGRESS: repair_TNS best 148075 vs 148075 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 39.4 | last meaningful line 14.9 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 14.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 162002 last 162002 rows 1 | before-window best 162002, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 57.7 | last meaningful line 24.2 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 43.2 | last meaningful line 17.0 h ago (288/1358 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 43.2 | last meaningful line 36.7 h ago (281/1364 lines) | NO-PROGRESS: no new non-iteration log line for 36.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 43.1 | last meaningful line 35.9 h ago (282/1351 lines) | NO-PROGRESS: no new non-iteration log line for 35.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 46.2 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 46.1 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 12.0 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 5.6 | grt rounds 4 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 20.8 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: overflow 49080 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:90652 -> 10:82833 | GRT-LABEL: DESIGN-FAIL: overflow 82833 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 49.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 6.6 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:42293 -> 10:42296 | GRT-LABEL: DESIGN-FAIL: overflow 42296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 9.7 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | tt_setup_measure_grt | 2.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_2_route | 9.3 | drt_violations best 74577 last 74577 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 151396 last 151396 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | tt_setup_repair_grt | 4.5 | repair_Remaining best 120625 last 120625 rows 57 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1293/1294 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.4 h ago (1290/1291 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 13.5 | last meaningful line 0.4 h ago (291/292 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 5.5 | last meaningful line 0.3 h ago (291/291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-2949856 | serdes__t16 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (5507/5507 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-102605-17928 | 102605 | signoff | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_562517_ff_91267 | so_562517_ff_91267 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_562517_tt_91267 | so_562517_tt_91267 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 91635.4 last 91635.4 rows 107 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_2_route | 30.4 | drt_violations best 2 last 2 rows 15 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 87585.3 last 87585.3 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 51895.7 last 51895.7 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | tt_setup_repair | 3.1 | repair_TNS best 20687.5 last 20687.5 rows 378 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 31112.9 last 31112.9 rows 311 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 38717.8 last 38717.8 rows 277 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 63653.6 last 63653.6 rows 192 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | tt_setup_repair | 1.2 | repair_TNS best 70124.4 last 70124.4 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | postcts_gate_TT | 7.6 | last meaningful line 0.0 h ago (30575/30575 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | tt_setup_repair | 1.9 | repair_Remaining best 120261 last 120261 rows 117 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-56068 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 3.0 | repair_TNS best 659918 last 659918 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2224321 | ot_s81sl_leaf__t74 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (277/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2311043 | ot_s81sl_leaf__t74 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (279/1286 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_1_grt | 6.6 | repair_Remaining best 409285 last 409285 rows 168 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5646/5647 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (1323/2057 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1226871-31967 | 1226871 | openroad | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1397966-29560 | 1397966 | openroad | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1400051-22491 | 1400051 | openroad | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1475961-29724 | 1475961 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1481904-11083 | 1481904 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1624395-26348 | 1624395 | openroad | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3811453-12286 | 3811453 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 97653.3 last 97653.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 133539 last 133539 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | postcts_gate_TT | 8.7 | last meaningful line 0.0 h ago (1021/1021 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_Violations best 572 last 588 rows 15 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 5125.41 last 5125.41 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | postcts_gate_TT | 6.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 99934 last 99934 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (2319/3483 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1346/1854 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (2078/2084 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-hd_spn_end-1747880 | hd_spn_end | 5_2_route | 3.6 | drt_violations best 11723 last 11723 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | pregrt_ff_hold | 3.9 | repair_Violations best 3328 last 3335 rows 94 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (12779/12779 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 3.9 | repair_Remaining best 187103 last 187103 rows 171 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | pregrt_ff_hold | 5.7 | repair_TNS best 21610.5 last 21610.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 11.4 | last meaningful line 0.5 h ago (288/1292 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 8.8 | repair_TNS best 61.638 last 61.638 rows 689 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 11.5 | drt_violations best 175581 last 175581 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 6_report | 6.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | abstract_exact | 6.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | postcts_gate_FF | 3.6 | last meaningful line -0.0 h ago (25543/25543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 6.4 | last meaningful line 3.5 h ago (86/86 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | otc-1656714-22896 | 1656714 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-1715976-3492 | 1715976 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-1787934-19473 | 1787934 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-1908685-770 | 1908685 | openroad | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-316660-542 | 316660 | openroad | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-3439192-12332 | 3439192 | openroad | 1.0 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-4077604-17825 | 4077604 | openroad | 0.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-4131877-24863 | 4131877 | openroad | 0.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | so_1828081_ff_8372 | so_1828081_ff_8372 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_1828081_tt_8372 | so_1828081_tt_8372 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-3791711 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 29.0 | last meaningful line 0.8 h ago (292/293 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | abstract_exact | 20.0 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-2561718 | sle_fw_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-1549345 | slice_station__t47 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (1723/1723 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.7 | last meaningful line 3.8 h ago (96/96 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-1589578-4113 | 1589578 | d648b4ded143 | 0.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1598607-6166 | 1598607 | d648b4ded143 | 0.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1611936-683 | 1611936 | d648b4ded143 | 0.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1630847-26736 | 1630847 | d648b4ded143 | 0.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1652908-30084 | 1652908 | d648b4ded143 | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1658624-32767 | 1658624 | d648b4ded143 | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1663202-27818 | 1663202 | d648b4ded143 | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1673705-10528 | 1673705 | d648b4ded143 | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1675562-24342 | 1675562 | d648b4ded143 | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1705639-7684 | 1705639 | d648b4ded143 | 0.0 | last meaningful line -0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | tt_setup_repair | 1.1 | repair_Remaining best 130982 last 130982 rows 110 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (8671/8671 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (10536/10536 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 50370.2 last 50370.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 8.0 | drt_violations best 103308 last 103308 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3809684 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.2 h ago (1280/2292 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 31896.5 last 31896.5 rows 80 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_1_grt | 7.6 | last meaningful line -0.0 h ago (3513/3517 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (3622/3642 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1773245 | kv3_hg_v1__r889141819 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-1624973 | kv3_hg_v1__r8dffc461a | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p2-2861305 | kv3_hg_v1p2 | 3_4_place_resized | 1.0 | repair_Remaining best 101669 last 101669 rows 137 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2936511 | kv3_hg_v1p3__r838481cd7 | 3_3_place_gp | 1.0 | overflow best 0.0979 last 0.0979 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-2242888 | kv3_hg_v1p3__r8c662a835 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1898635 | kv3_hg_v1p4 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2746809 | kv3_hg_v1p5 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2983854 | kv3_hg_v1p6 | 3_3_place_gp | 1.0 | overflow best 0.1 last 0.1 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v3-2646806 | kv3_hg_v3 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5885/5885 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1577900 | serdes__t15 | 3_3_place_gp | 1.5 | overflow best 0.509 last 0.509 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 3_3_place_gp | 0.8 | overflow best 0.9229 last 0.9229 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7317/7317 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 5_2_route | 4.7 | drt_violations best 21573 last 21573 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2715318 | slw_fe_v1 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (396/396 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | eco2-route-480678 | eco2-route | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1246314-19379 | 1246314 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1384396-20769 | 1384396 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1057166 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (72/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 6.5 | drt_violations best 9058 last 9058 rows 8 | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (3488/3503 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 31263.6 last 31263.6 rows 350 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (259/1310 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6108/6108 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_TT | 12.6 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (10088/10088 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | pregrt_ff_hold | 6.7 | repair_TNS best 116184 last 116184 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 6.0 | drt_violations best 261083 last 261083 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-fin-3006857 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2956901-31464 | 2956901 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2956905-16915 | 2956905 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2973617-15197 | 2973617 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2980251-18740 | 2980251 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3007207-7637 | 3007207 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3007659-32178 | 3007659 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3022392-8245 | 3022392 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3043199-18976 | 3043199 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3043922-16993 | 3043922 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3043926-10752 | 3043926 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | tt_setup_repair | 1.7 | repair_TNS best 3381.81 last 3381.81 rows 4 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 157329 last 157329 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1049/1049 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (1104/1104 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6042/6042 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 50839.7 last 50839.7 rows 646 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5132/5133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 143302 last 143302 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 19200.8 last 19200.8 rows 259 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 124212 last 124212 rows 137 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 55163.5 last 55163.5 rows 205 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 180647 last 180647 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_4_place_resized | 6.5 | last meaningful line 0.3 h ago (652/652 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | tt_setup_repair | 1.5 | repair_Viol best 172 last 172 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 1.6 | last meaningful line 0.3 h ago (11375/11375 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 25.6 | last meaningful line 1.3 h ago (299/1306 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5818/5818 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 6_report | 15.7 | last meaningful line 0.2 h ago (69/69 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (6202/6202 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | abstract_exact | 6.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 7.0 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | otc-1192438-7461 | 1192438 | openroad | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-1285923-29253 | 1285923 | openroad | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-1333087-28925 | 1333087 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-1359639-15299 | 1359639 | openroad | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-3156602-5523 | 3156602 | 651e96a43619 | 0.4 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-3260801-16913 | 3260801 | 651e96a43619 | 0.4 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-70505-26899 | 70505 | 651e96a43619 | 0.2 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-801251-21648 | 801251 | 651e96a43619 | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_court-2306314 | s81leaffp-pg-t75_court | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (232/238 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_ctl-4092867 | s81leaffp-pg-t75_ctl | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3184563 | col_h10_r1__t1 | tt_setup_repair | 0.5 | repair_TNS best 13472 last 13472 rows 247 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-3999963 | col_h9_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 6.2 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3535763 | kv3_pc | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 7.9 | last meaningful line 4.8 h ago (87/87 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 5.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 4_2_tapbal_grt | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-4117845-24057 | 4117845 | merged.clip | 1.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-4118238-1874 | 4118238 | merged.clip | 1.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 36.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 5.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | postcts_gate_FF | 6.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 56.2 | repair_TNS best 13210.8 last 13210.8 rows 91 | before-window best 13519.7, window best 13210.8 | PROGRESS: repair_TNS improved 2.3 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_1_grt | 4.5 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | tt_setup_repair_grt | 4.9 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 30.0 | drt_violations best 3979 last 3979 rows 12 | before-window best 184221, window best 3979 | PROGRESS: drt_violations improved 97.8 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 18.8 | drt_violations best 3371 last 4207 rows 20 | before-window best 4444, window best 3371 | PROGRESS: drt_violations improved 24.1 % in window |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | tt_setup_repair_grt | 2.1 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 20.7 | drt_violations best 3583 last 3583 rows 17 | before-window best 14054, window best 3583 | PROGRESS: drt_violations improved 74.5 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_1_grt | 6.1 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 25.2 | drt_violations best 97102 last 97102 rows 6 | before-window best 144140, window best 97102 | PROGRESS: drt_violations improved 32.6 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 19.9 | drt_violations best 5 last 5 rows 48 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 29.6 | drt_violations best 77759 last 77759 rows 3 | before-window best 362482, window best 77759 | PROGRESS: drt_violations improved 78.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-serdes__t14-3023869 | serdes__t14 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 48.9 | drt_violations best 322 last 322 rows 22 | before-window best 15663, window best 322 | PROGRESS: drt_violations improved 97.9 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 20.3 | drt_violations best 6520 last 24804 rows 18 | before-window best 7595, window best 6520 | PROGRESS: drt_violations improved 14.2 % in window |  |
| epyc9 | dpkit-serdes__t12-753936 | serdes__t12 | 3_5_place_dp | 1.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 24.5 | last meaningful line 0.8 h ago (307/308 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 28.4 | drt_violations best 2144 last 11000 rows 18 | before-window best 3575, window best 2144 | PROGRESS: drt_violations improved 40.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 32.9 | drt_violations best 256151 last 256151 rows 3 | before-window best 593441, window best 256151 | PROGRESS: drt_violations improved 56.8 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 43.2 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8511) |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 21, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'YOUNG': 176, 'NO-DATA': 16, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 58.2 | repair_TNS best 12830.2 last 12830.2 rows 94 | before-window best 13022.2, window best 12830.2 | NO-PROGRESS: repair_TNS best 12830.2 vs 13022.2 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 19582.3 last 19582.3 rows 1 | before-window best 19582.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | pregrt_ff_hold | 7.7 | repair_TNS best 146682 last 146682 rows 1 | before-window best 146682, window best 146682 | NO-PROGRESS: repair_TNS best 146682 vs 146682 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 31.4 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.9 | last meaningful line 6.0 h ago (96/96 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 41.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 55.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 51.3 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | pregrt_ff_hold | 8.9 | repair_TNS best 116184 last 116184 rows 1 | before-window best 116184, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 41.7 | last meaningful line 17.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 17.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 54538.9 last 54538.9 rows 1 | before-window best 54538.9, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 120518 last 120518 rows 1 | before-window best 120518, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3184563 | col_h10_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 132111 last 132111 rows 1 | before-window best 132111, window best 132111 | NO-PROGRESS: repair_TNS best 132111 vs 132111 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 45.2 | last meaningful line 19.0 h ago (288/1361 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 45.2 | last meaningful line 38.3 h ago (281/1365 lines) | NO-PROGRESS: no new non-iteration log line for 38.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 45.1 | last meaningful line 37.5 h ago (282/1352 lines) | NO-PROGRESS: no new non-iteration log line for 37.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 48.2 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 48.1 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 7.6 | grt rounds 5 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 -> 25:1863 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 22.8 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: overflow 49080 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 51.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:2243 -> 10:1968 | GRT-LABEL: DESIGN-FAIL: overflow 1968 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 8.6 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 11.9 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:28008 -> 10:1978 | GRT-LABEL: DESIGN-FAIL: overflow 1978 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 27.8 | grt rounds 2 overflow 5:45914 -> 10:37299 | GRT-LABEL: DESIGN-FAIL: overflow 37299 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | tt_setup_measure_grt | 4.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_2_route | 4.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4046/4046 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6413/6413 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 4_1_cts | 0.5 | repair_Viol best 215 last 215 rows 92 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6465/6465 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 41951.2 last 41951.2 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (1281/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 17291 last 17291 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 176 last 199 rows 40 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 3949 last 3949 rows 4 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 1418 last 1418 rows 8 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (1276/1276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 10.2 | drt_violations best 23810 last 23810 rows 2 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 757 last 757 rows 8 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 15.5 | drt_violations best 133059 last 133059 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 7.5 | last meaningful line 0.5 h ago (304/305 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (3941/3941 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | pregrt_ff_hold | 4.7 | repair_TNS best 275.68 last 275.68 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ot-rb-2397707-1-iter0 | ot-rb-2397707-1-iter0 | iter0 | 0.6 | last meaningful line 0.1 h ago (238/238 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pv5b623e07-257808 | col_h10_r0_p4__t1 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 163859 last 163859 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | generate_abstract | 32.4 | last meaningful line 0.3 h ago (95/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 6950.67 last 6950.67 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 5_1_grt | 6.6 | last meaningful line 0.5 h ago (1284/2293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-4058858 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.9 | overflow best 0.443 last 0.4434 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-386382 | col_h9_r2__t1 | 3_4_place_resized | 0.6 | repair_Remaining best 23409 last 23409 rows 57 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 2.0 | repair_TNS best 120739 last 120739 rows 366 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p4-181300 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6682 last 0.6804 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v1p5-83396 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.0996 last 0.0996 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v3-2311410 | kv3_pc_v3 | 3_3_place_gp | 1.7 | overflow best 0.6398 last 0.6398 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v12-131787 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8056 last 0.8056 rows 12 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7663/7663 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | postcts_gate_FF | 8.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | tt_setup_repair | 3.4 | repair_TNS best 21670.1 last 21670.1 rows 720 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (1971/1986 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | hat_gate_after_TT | 3.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | postcts_gate_TT | 4.1 | last meaningful line 0.2 h ago (38077/38077 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1134657-31570 | 1134657 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1556560-29053 | 1556560 | openroad | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1600218-24600 | 1600218 | openroad | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1605062-28112 | 1605062 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3811453-12286 | 3811453 | extract | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-668227-5197 | 668227 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 76534.5 last 76534.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_2_route | 10.7 | drt_violations best 55202 last 55202 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 8.2 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 56208 last 56208 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | tt_setup_repair_grt | 5.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.1 h ago (1288/1289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 6_1_fill | 10.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.1 h ago (1292/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 5_2_route | 6.0 | drt_violations best 72477 last 72477 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_2_route | 5.4 | last meaningful line 0.0 h ago (267/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 5.9 | last meaningful line 1.3 h ago (318/1326 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (13377/13377 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 5.9 | repair_TNS best 7294.44 last 7294.44 rows 434 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 13.4 | last meaningful line 2.5 h ago (288/1297 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | pregrt_ff_hold | 10.8 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 5.6 | drt_violations best 132973 last 132973 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 8.4 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc2 | otc-1195897-23770 | 1195897 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | otc-3214701-12047 | 3214701 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | otc-3373108-5327 | 3373108 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-515681-26400 | 515681 | openroad | 1.1 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 31.2 | last meaningful line 1.2 h ago (296/297 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t47-1549345 | slice_station__t47 | 5_3_fillcell | 2.4 | last meaningful line -0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1013983-4651 | 1013983 | 63bb24d399d3 | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1015956-6605 | 1015956 | 63bb24d399d3 | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1018290-4125 | 1018290 | 63bb24d399d3 | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1066575-21676 | 1066575 | 63bb24d399d3 | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1072148-24780 | 1072148 | 63bb24d399d3 | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-749356-21253 | 749356 | 63bb24d399d3 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-821360-4885 | 821360 | 63bb24d399d3 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-874817-9993 | 874817 | 63bb24d399d3 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-896617-17005 | 896617 | 63bb24d399d3 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-943830-26788 | 943830 | 63bb24d399d3 | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-kv3-hg-v1p4-dump-3091259 | kv3-hg-v1p4-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 140008 last 140008 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1287/2293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 92 last 106 rows 53 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (3481/3481 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (2318/3375 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 12746.6 last 12746.6 rows 9 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_Violations best 1142 last 1142 rows 11 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 8.9 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | pregrt_ff_hold | 3.6 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (6073/6073 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | hat_gate_before_FF | 2.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (5394/5394 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | eco2-route-480678 | eco2-route | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.5 h ago (72/78 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 4313.68 last 4313.68 rows 412 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 32597.1 last 32597.1 rows 320 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 8.2 | last meaningful line 0.1 h ago (1284/1285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 5_2_route | 3.1 | drt_violations best 21290 last 21290 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 2.9 | last meaningful line 1.0 h ago (309/1317 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_TT | 14.9 | last meaningful line -0.0 h ago (49223/49223 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 3.5 | last meaningful line 0.3 h ago (10986/10986 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_io_cor_v1-1239632 | kv3_io_cor_v1 | 3_3_place_gp | 0.6 | overflow best 0.0997 last 0.0997 rows 50 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | pregrt_ff_hold | 2.1 | repair_TNS best 25355.5 last 25355.5 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3580492 | kv3_pv_v6n | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (8007/8007 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | tt_setup_repair | 1.8 | repair_TNS best 1782.6 last 1782.6 rows 86 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_sys_SD_v1-4118795 | kv3_sys_SD_v1 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (253/254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | hat_gate_after_FF | 3.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-fin-2035636 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1727926-9383 | 1727926 | openroad | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2194227-29321 | 2194227 | openroad | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2220796-3770 | 2220796 | openroad | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6413/6413 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | tt_setup_repair | 1.4 | repair_TNS best 272667 last 272667 rows 54 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (3523/3554 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.8 | last meaningful line 0.3 h ago (73/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 0.8 h ago (73/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 0.8 h ago (72/78 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6366/6366 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | tt_setup_repair | 4.0 | repair_TNS best 42957.4 last 42957.4 rows 685 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 28875.4 last 28875.4 rows 93 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6007/6007 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | 3_4_place_resized | 2.5 | last meaningful line 0.2 h ago (347/347 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_5_place_dp | 8.7 | last meaningful line 1.0 h ago (161/161 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (11647/11647 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 4_1_cts | 2.8 | last meaningful line 0.2 h ago (7255/7255 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6418/6418 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 5.6 | last meaningful line 0.1 h ago (11175/11175 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 5.3 | last meaningful line 0.1 h ago (11042/11042 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 3_3_place_gp | 1.2 | overflow best 0.8431 last 0.8523 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (5702/5702 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (167/167 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (7124/7124 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | pregrt_ff_hold | 1.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 60.0 |  | NO-DATA: no log found |  |
| intel1 | otc-103120-20655 | 103120 | deck_pin | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-107106-32692 | 107106 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-326805-6922 | 326805 | e70a832e6bff | 0.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-3408239-31901 | 3408239 | e70a832e6bff | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-3409844-2128 | 3409844 | e70a832e6bff | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-4003508-4989 | 4003508 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-4003995-30122 | 4003995 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-4122349-22527 | 4122349 | e70a832e6bff | 0.3 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-72886-24226 | 72886 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-83569-686 | 83569 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-94511-14862 | 94511 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-94521-25429 | 94521 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-99208-22107 | 99208 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | otc-99418-13369 | 99418 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel1 | s81leaffp-pg-t75_ctl-4092867 | s81leaffp-pg-t75_ctl | 5_1_grt | 2.5 | last meaningful line 1.8 h ago (233/242 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | so_2724873_ff_98476 | so_2724873_ff_98476 | signoff | 1.2 |  | NO-DATA: empty log |  |
| intel1 | so_2724873_tt_98476 | so_2724873_tt_98476 | signoff | 1.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2795477 | col_h9_r0_p3__t1 | tt_setup_repair | 0.2 | repair_TNS best 35178.4 last 35178.4 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6775/6775 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 25049.3 last 25049.3 rows 412 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 8.2 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3859896 | kv3_hg_v1p2 | 3_3_place_gp | 0.7 | overflow best 0.2129 last 0.2129 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p4-1597292 | kv3_hg_v1p4 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-236455 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-644596 | kv3_pc_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 7.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 2.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 38.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | tt_setup_repair | 2.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | hat_gate_before_FF | 8.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 7.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 8.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 32.0 | drt_violations best 820 last 1914 rows 18 | before-window best 184221, window best 820 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 20.8 | drt_violations best 3100 last 3100 rows 22 | before-window best 3371, window best 3100 | PROGRESS: drt_violations improved 8.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 27.2 | drt_violations best 95464 last 95464 rows 7 | before-window best 106385, window best 95464 | PROGRESS: drt_violations improved 10.3 % in window |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 13.5 | drt_violations best 30728 last 30728 rows 2 | before-window best 175581, window best 30728 | PROGRESS: drt_violations improved 82.5 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 31.6 | drt_violations best 19926 last 19926 rows 6 | before-window best 362482, window best 19926 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2332831 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_1_grt | 5.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | tt_setup_repair | 2.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 51.1 | drt_violations best 49 last 49 rows 34 | before-window best 7479, window best 49 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 8.8 | drt_violations best 4156 last 4156 rows 12 | before-window best 164869, window best 4156 | PROGRESS: drt_violations improved 97.5 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 22.6 | drt_violations best 6520 last 8181 rows 20 | before-window best 6829, window best 6520 | PROGRESS: drt_violations improved 4.5 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 8.2 | drt_violations best 127485 last 127485 rows 3 | before-window best 261083, window best 127485 | PROGRESS: drt_violations improved 51.2 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | pregrt_ff_hold | 3.8 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 30.7 | drt_violations best 2144 last 4465 rows 19 | before-window best 3181, window best 2144 | PROGRESS: drt_violations improved 32.6 % in window |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 34.9 | drt_violations best 182063 last 182063 rows 4 | before-window best 298437, window best 182063 | PROGRESS: drt_violations improved 39.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 45.2 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8031) |  |

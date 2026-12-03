# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 17, 'YOUNG': 201, 'NO-DATA': 21, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 236335 last 236335 rows 1 | before-window best 236335, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 168655 last 168655 rows 1 | before-window best 168655, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3712342 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 148075 last 148075 rows 1 | before-window best 148075, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 76534.5 last 76534.5 rows 1 | before-window best 76534.5, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 32.4 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 42.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 56.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 21554.1 last 21554.1 rows 1 | before-window best 21554.1, window best 21554.1 | NO-PROGRESS: repair_TNS best 21554.1 vs 21554.1 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 52.5 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | tt_setup_repair_grt | 12.9 | repair_Violations best 0 last 0 rows 55 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -315.52 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 42.7 | last meaningful line 18.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 133648 last 133648 rows 1 | before-window best 133648, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 31.7 | drt_violations best 2144 last 2983 rows 20 | before-window best 2144, window best 2983 | NO-PROGRESS: drt_violations best 2983 vs 2144 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 46.2 | drt_violations best 4307 last 7209 rows 20 | before-window best 4307, window best 7209 | NO-PROGRESS: drt_violations best 7209 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 46.2 | last meaningful line 20.0 h ago (288/1362 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 46.2 | last meaningful line 39.1 h ago (281/1366 lines) | NO-PROGRESS: no new non-iteration log line for 39.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 46.1 | last meaningful line 38.3 h ago (282/1353 lines) | NO-PROGRESS: no new non-iteration log line for 38.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 49.2 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 49.1 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_1_grt | 5.5 | grt rounds 2 overflow 5:1509 -> 10:1259 | GRT-LABEL: DESIGN-FAIL: overflow 1259 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 8.6 | grt rounds 5 overflow 5:20555 -> 10:6276 -> 15:3202 -> 20:2717 -> 25:1863 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_1_grt | 1.8 | grt rounds 2 overflow 5:6292 -> 10:2844 | GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 5_1_grt | 7.6 | grt rounds 3 overflow 5:110715 -> 10:2142 -> 15:1813 | GRT-LABEL: DESIGN-FAIL: overflow 2142 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 23.8 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 11.6 | grt rounds 1 overflow 5:39454 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 52.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:1800 -> 10:1591 | GRT-LABEL: DESIGN-FAIL: overflow 1591 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:106268 -> 10:3579 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 9.9 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:28008 -> 10:1978 | GRT-LABEL: DESIGN-FAIL: overflow 1978 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_2_route | 5.5 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvc9270d09-3752115 | col_h10_r0_p4__t1 | 3_3_place_gp | 0.5 | overflow best 0.4142 last 0.415 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 7.9 | drt_violations best 69768 last 69768 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 2618.72 last 2618.72 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7302/7302 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-3495467 | col_h9_r0_p5__t1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | hat_gate_before_FF | 59.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 41951.2 last 41951.2 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1293/1294 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 154 last 176 rows 21 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 154 last 173 rows 31 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 285 last 285 rows 12 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 168 last 198 rows 32 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 16.5 | drt_violations best 133059 last 133059 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 8.5 | drt_violations best 169172 last 169172 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_1_grt | 5.7 | last meaningful line 0.5 h ago (304/1875 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | ot-rb-4179075-0-final.drc | ot-rb-4179075-0-final.drc | final.drc | 0.2 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (1280/2284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | merged_gds_drc | 33.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 6950.67 last 6950.67 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (823/823 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (1287/2296 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2136051 | col_h9_r0_p5__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (1115/1115 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 174 last 190 rows 28 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 3.0 | repair_Viol best 215 last 215 rows 15 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1842501 | hd_lep0N_w | pregrt_ff_hold | 0.9 | repair_TNS best 5133.79 last 5133.79 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v3-2311410 | kv3_pc_v3 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-131787 | kv3_pv_v12 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-2020810 | kv3_pv_v5 | 3_3_place_gp | 0.8 | overflow best 0.2013 last 0.2013 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (7898/7898 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 9.6 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2781684 | serdes__t4 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (10488/10488 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | pregrt_ff_hold | 4.4 | repair_TNS best 233038 last 233038 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (1984/2001 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | postcts_gate_FF | 4.7 | last meaningful line 0.1 h ago (511/511 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_2_route | 5.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2143036 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 0.7 | overflow best 0.6407 last 0.6407 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-2349113 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 0.6 | repair_Viol best 4022 last 4022 rows 139 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | otc-2047772-11389 | 2047772 | dump.otrun | 0.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2057042-7555 | 2057042 | dump.otrun | 0.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2648798-8713 | 2648798 | macros_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3127741-27898 | 3127741 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3132836-11619 | 3132836 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3137706-10385 | 3137706 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3141999-29916 | 3141999 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3157661-20351 | 3157661 | openroad | 0.3 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3179972-8987 | 3179972 | openroad | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3373241-31370 | 3373241 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3411607-6896 | 3411607 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3420286-19418 | 3420286 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3484526-11420 | 3484526 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3513466-1367 | 3513466 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_2_route | 11.7 | drt_violations best 55202 last 55202 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_1_grt | 6.5 | last meaningful line 0.2 h ago (2331/3364 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 113843 last 113843 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 56208 last 56208 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | postcts_gate_FF | 6.6 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_2_route | 6.4 | drt_violations best 59125 last 59125 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 6.9 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 6.9 | repair_Viol best 453 last 453 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | tt_setup_repair | 6.9 | repair_TNS best 304.984 last 304.984 rows 754 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 14.4 | last meaningful line 3.5 h ago (288/1298 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | pregrt_ff_hold | 11.8 | repair_TNS best 51953.4 last 51953.4 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 6.6 | drt_violations best 36071 last 36071 rows 2 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | otc-1086670-29513 | 1086670 | openroad | 0.4 | last meaningful line 0.1 h ago (1015/1015 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-1089240-8793 | 1089240 | openroad | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-2556316-21648 | 2556316 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-2835847-15741 | 2835847 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2843706-5857 | 2843706 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2922728-14309 | 2922728 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2934989-28522 | 2934989 | openroad | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2941977-8998 | 2941977 | openroad | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3046949-4501 | 3046949 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-3139828-12442 | 3139828 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-3373108-5327 | 3373108 | openroad | 1.0 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | so_3107327_ff_42977 | so_3107327_ff_42977 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_3107327_tt_42977 | so_3107327_tt_42977 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-2750586 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 410 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2617504 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 32.2 | last meaningful line 2.2 h ago (296/297 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-2154022 | kv3_pv_v5ne | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | eco2-base-1677918 | eco2-base | signoff | 0.6 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2537688-18901 | 2537688 | 86d1892c80a2 | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2636100-21890 | 2636100 | 86d1892c80a2 | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2655185-10852 | 2655185 | 86d1892c80a2 | 0.2 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2685930-11958 | 2685930 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2734391-28515 | 2734391 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2734523-11137 | 2734523 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2734753-20905 | 2734753 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2776312-9087 | 2776312 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2780778-15217 | 2780778 | 86d1892c80a2 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2887227-24419 | 2887227 | 86d1892c80a2 | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-col-h10-r0-p4--t1--pvd11cc58b-dump-3801557 | col-h10-r0-p4--t1--pvd11cc58b-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | ap-ageom-kw-col-h9-r2--t1--clb8d86cd5--pvf0595d0f-dump-3801690 | col-h9-r2--t1--clb8d86cd5--pvf0595d0f-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | tt_setup_repair | 4.9 | repair_TNS best 21472.9 last 21472.9 rows 313 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | tt_setup_repair | 4.9 | repair_TNS best 111683 last 111683 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-1293584 | col_h10_r0_p4__t1 | 3_3_place_gp | 0.7 | overflow best 0.1998 last 0.1998 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-3148439 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 1194 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2239669 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7478 last 0.7478 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-306880 | col_h9_r0_p5__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2797866 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.457 last 0.457 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (1276/1277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 108625 last 108625 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-2797552 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4661 last 0.4725 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_1_grt | 4.3 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 10.9 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (1278/1279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 10.2 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-306417 | ot_s81sl_kv_leaf__t5 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.9 | overflow best 0.3138 last 0.5744 rows 58 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-serdes__t12-1292295 | serdes__t12 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (6172/6172 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (6034/6034 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | postcts_gate_TT | 4.2 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_1_grt | 4.1 | last meaningful line 0.3 h ago (1316/1906 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (5489/5489 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3473439 | svc_lo_dsdv_svc_rs__t4 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (755/755 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t6-2592586 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (683/683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2066448 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (715/715 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | eco2-r0-1455378 | eco2-r0 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | eco2-v2-1510093 | eco2-v2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3698796-1-iter0_digest | ot-rb-3698796-1-iter0_digest | iter0_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4055/4055 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 639.128 last 639.128 rows 33 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4566 last 0.4566 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-4140093 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.2956 last 0.2956 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5236/5236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 103311 last 103311 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 14501.2 last 14501.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2453779 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 6_report | 4.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-187324 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (488/488 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | postcts_gate_FF | 15.9 | last meaningful line 0.0 h ago (6766/6766 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (271/1276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3580492 | kv3_pv_v6n | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (8162/8162 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.4 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | postcts_gate_FF | 4.5 | last meaningful line 0.0 h ago (534/534 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-4009941 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.3 | overflow best 0.6196 last 0.6374 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3473650 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3542717 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.5 | repair_Viol best 4033 last 4033 rows 76 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | otc-410962-28493 | 410962 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-440097-5125 | 440097 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-459351-10145 | 459351 | openroad | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (6520/6520 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | tt_setup_repair | 2.4 | repair_Violations best 2357 last 2357 rows 5 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (1282/2287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 4.8 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.8 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.9 | last meaningful line 1.8 h ago (72/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.0 h ago (73/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 279.341 last 279.341 rows 10 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 31609.7 last 31609.7 rows 147 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | tt_setup_repair | 2.3 | repair_TNS best 1312.49 last 1312.49 rows 422 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6381/6381 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Eo-4103340 | kv3_hub_Eo | postplace_setup | 3.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (6778/6778 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 4.9 | last meaningful line 0.3 h ago (11674/11674 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | tt_setup_repair | 3.8 | repair_Viol best 517 last 517 rows 14 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6732/6732 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (11268/11268 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 6.3 | last meaningful line 0.3 h ago (11137/11137 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 4.8 | last meaningful line 0.3 h ago (5756/5756 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (5468/5469 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (267/1271 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (7189/7189 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (277/1282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 61.0 |  | NO-DATA: no log found |  |
| intel1 | otc-103120-20655 | 103120 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-107106-32692 | 107106 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-1611917-6900 | 1611917 | b14bbe8d43a6 | 0.2 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-1638821-8699 | 1638821 | b14bbe8d43a6 | 0.2 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-353100-29143 | 353100 | b14bbe8d43a6 | 1.0 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | otc-4003508-4989 | 4003508 | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | otc-4003995-30122 | 4003995 | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | otc-72886-24226 | 72886 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-83569-686 | 83569 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-94511-14862 | 94511 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-94521-25429 | 94521 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-99208-22107 | 99208 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel1 | otc-99418-13369 | 99418 | shorts | 1.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2795477 | col_h9_r0_p3__t1 | pregrt_ff_hold | 1.2 | repair_TNS best 133539 last 133539 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.3 h ago (72/84 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 149538 last 149538 rows 85 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4068297 | kv3_pc | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-236455 | kv3_pc_v1 | 3_5_place_dp | 2.8 | last meaningful line 0.8 h ago (67/67 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-596167 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.4023 last 0.4023 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-644596 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (64/64 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | kvhgland_lib_c_TT | kvhgland_lib_c_TT | run_TT | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 8.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | tt_setup_repair | 1.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | tt_setup_repair | 1.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 3.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 39.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | postcts_gate_TT | 10.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_1_grt | 8.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 9.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 33.0 | drt_violations best 337 last 337 rows 24 | before-window best 47491, window best 337 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 21.8 | drt_violations best 2909 last 2909 rows 23 | before-window best 3371, window best 2909 | PROGRESS: drt_violations improved 13.7 % in window |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 14.5 | drt_violations best 6519 last 6519 rows 5 | before-window best 175581, window best 6519 | PROGRESS: drt_violations improved 96.3 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 32.8 | drt_violations best 17833 last 17833 rows 9 | before-window best 362482, window best 17833 | PROGRESS: drt_violations improved 95.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1567689 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 52.1 | drt_violations best 13 last 13 rows 43 | before-window best 4353, window best 13 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 9.8 | drt_violations best 3386 last 3386 rows 13 | before-window best 32512, window best 3386 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 498 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 23.6 | drt_violations best 6520 last 8181 rows 20 | before-window best 6520, window best 8181 | PROGRESS: drt_violations: falling inside the active iteration (8181 -> 7741) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 9.2 | drt_violations best 127485 last 127485 rows 3 | before-window best 261083, window best 127485 | PROGRESS: drt_violations improved 51.2 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 35.9 | drt_violations best 182063 last 182063 rows 4 | before-window best 256151, window best 182063 | PROGRESS: drt_violations improved 28.9 % in window |  |

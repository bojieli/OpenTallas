# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'UNSIGNABLE': 1, 'GRT-LABEL': 10, 'YOUNG': 200, 'NO-DATA': 17, 'KEEP': 7, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 176448 last 176448 rows 1 | before-window best 176448, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 27.3 | drt_violations best 3 last 3 rows 51 | before-window best 3, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2658298 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 232447 last 232447 rows 1 | before-window best 232447, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2879524 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | CANCELLED |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | pregrt_ff_hold | 9.6 | repair_TNS best 59633.2 last 59633.2 rows 1 | before-window best 59633.2, window best 59633.2 | NO-PROGRESS: repair_TNS best 59633.2 vs 59633.2 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 38.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 51.7 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 121200 last 121200 rows 1 | before-window best 121200, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 48.0 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 38.2 | last meaningful line 13.6 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 13.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 56.5 | last meaningful line 24.1 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 41.7 | last meaningful line 15.5 h ago (288/1355 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 41.7 | last meaningful line 35.5 h ago (281/1363 lines) | NO-PROGRESS: no new non-iteration log line for 35.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 41.6 | last meaningful line 34.7 h ago (282/1350 lines) | NO-PROGRESS: no new non-iteration log line for 34.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 44.7 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 44.6 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 10.5 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 20.6 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:20555 -> 10:6276 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 19.0 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 48.1 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t30-4179937 | ot_s81sl_leaf__t30 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:10341 -> 10:6448 | GRT-LABEL: DESIGN-FAIL: overflow 6448 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 8.4 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 24.3 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7646/7646 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | pregrt_ff_hold | 1.0 | repair_TNS best 279119 last 279119 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 21.8 | last meaningful line 0.4 h ago (2362/3448 lines) | YOUNG: evidence 4.6 h < 6 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1631533 | col_h10_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 101651 last 101651 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cld01bb4ae-2775713 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (1167/1167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-2692835 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (1279/1280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.4 h ago (1289/1290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1285/1286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 6.7 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2563963 | col_h9_r2__t1 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.0 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 6.7 | last meaningful line 0.8 h ago (277/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (988/988 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-2949856 | serdes__t16 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2630897 | sle_su_l1 | 3_3_place_gp | 0.3 | overflow best 0.4933 last 0.4933 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | abstract_exact | 8.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5355/5355 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | eco2-base-1401367 | eco2-base | signoff | 3.9 | last meaningful line 3.8 h ago (2/2 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-2866868-17804 | 2866868 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2866869-29040 | 2866869 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3020155 | col_h10_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 109713 last 109713 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_2_route | 28.6 | drt_violations best 121042 last 121042 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 28.3 | drt_violations best 9539 last 9539 rows 5 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | tt_setup_repair | 2.9 | repair_TNS best 12760.2 last 12760.2 rows 109 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.3 h ago (72/80 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | tt_setup_repair | 1.3 | repair_TNS best 131807 last 131807 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2767315 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 218 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | tt_setup_repair | 1.3 | repair_TNS best 142313 last 142313 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-coll_ft__cla4a25d77-2644126 | coll_ft | 5_2_route | 2.0 | drt_violations best 11644 last 11644 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1967961 | dsdv_slice_lepw_mus_LP__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.5227 last 0.5227 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 11.0 | drt_violations best 32908 last 32908 rows 6 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5-205855 | kv3_pv_v5 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t5-6116 | ot_s81sl_kv_leaf__t5 | pregrt_ff_hold | 1.3 | repair_TNS best 302097 last 302097 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.7882 last 0.7882 rows 19 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-56068 | ot_s81sl_leaf__t60 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2224321 | ot_s81sl_leaf__t74 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (7831/7831 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2311043 | ot_s81sl_leaf__t74 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7755/7755 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | tt_setup_repair_grt | 4.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2042857 | serdes__t4 | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (8571/8571 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1183628-23528 | 1183628 | deck_pin | 0.8 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2826023-7675 | 2826023 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2836039-16544 | 2836039 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2851510-30124 | 2851510 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2864715-18679 | 2864715 | openroad | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81leaffp-pg-t74_court-2745052 | s81leaffp-pg-t74_court | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | tt_setup_repair | 5.1 | repair_TNS best 673.143 last 673.143 rows 406 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (7462/7462 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 133539 last 133539 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_1_grt | 7.0 | last meaningful line 0.5 h ago (1284/2298 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 4532.43 last 4532.43 rows 91 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 164933 last 164933 rows 79 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 74657.8 last 74657.8 rows 263 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 873.619 last 873.619 rows 58 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 2090.27 last 2090.27 rows 289 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-hd_ctl_n-395869 | hd_ctl_n | abstract_exact | 2.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | 5_1_grt | 2.2 | last meaningful line 1.0 h ago (268/1319 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | pregrt_ff_hold | 1.7 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-hd_spn_end-1747880 | hd_spn_end | 5_2_route | 1.9 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8368/8368 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 6.9 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 6.9 | last meaningful line 2.0 h ago (318/1327 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 9.6 | last meaningful line 0.8 h ago (302/1309 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v12-999263 | kv3_pv_v12 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (12622/12622 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6899/6899 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | tt_setup_repair | 3.9 | repair_TNS best 2695.47 last 2695.47 rows 399 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 7.0 | repair_TNS best 1060.34 last 1060.34 rows 311 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 9.7 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 5_2_route | 4.0 | drt_violations best 16658 last 16658 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | 5_2_route | 4.2 | drt_violations best 11235 last 11235 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl1653104c-1913828 | slice_station__t30 | 5_2_route | 1.8 | drt_violations best 5969 last 5969 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 5_2_route | 4.5 | drt_violations best 19932 last 19932 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | 5_2_route | 5.2 | drt_violations best 19218 last 19218 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.6 | last meaningful line 1.8 h ago (86/86 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | otc-1122504-28283 | 1122504 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-1896001-21380 | 1896001 | parent_only_32 | 1.8 | last meaningful line -0.0 h ago (140/140 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1677678 | col_h9_r0_p3__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-3791711 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 27.7 | last meaningful line 0.6 h ago (286/287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | pregrt_ff_hold | 6.0 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | abstract_exact | 18.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-2561718 | sle_fw_v1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8391 last 0.8391 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v2__cle312294d-2552625 | slw_fe_v2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.698 last 0.698 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.4 | last meaningful line 2.5 h ago (96/96 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | eco2-base-3627538 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3775593-4877 | 3775593 | e430faed255b | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3782377-2189 | 3782377 | e430faed255b | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3824634-30356 | 3824634 | e430faed255b | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3826753-29456 | 3826753 | e430faed255b | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3879929-28822 | 3879929 | 673d5d49ac4b | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3879931-4757 | 3879931 | 673d5d49ac4b | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3879933-13732 | 3879933 | 673d5d49ac4b | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3879935-32283 | 3879935 | 673d5d49ac4b | 0.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-serdes--t1--clb45db5be-dump-2317619 | serdes--t1--clb45db5be-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3024227 | cbn_q01 | 3_3_place_gp | 1.3 | overflow best 0.0989 last 0.0989 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 28.3 | drt_violations best 362482 last 362482 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 50370.2 last 50370.2 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 24096.9 last 24096.9 rows 566 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2121824 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4577 last 0.4577 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 7149.63 last 7149.63 rows 256 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2793890 | col_h9_r1__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 161870 last 161870 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3809684 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 157537 last 157537 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 119199 last 119199 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 16.0 | drt_violations best 149 last 149 rows 9 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1773245 | kv3_hg_v1__r889141819 | 2_3_floorplan_tapcell | 0.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-1624973 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-2242888 | kv3_hg_v1p3__r8c662a835 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1898635 | kv3_hg_v1p4 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 5.4 | last meaningful line 0.5 h ago (309/1316 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5422/5422 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1577900 | serdes__t15 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1422593 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.2165 last 0.2165 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2400559 | slw_fw_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (367/367 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-route-2892962 | eco2-route | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-1923485-16881 | 1923485 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1923488-16126 | 1923488 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2348715-13555 | 2348715 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 5.3 | drt_violations best 9758 last 9758 rows 6 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-334951 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4321 last 0.4331 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3716/3717 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 11.4 | last meaningful line 0.1 h ago (2153/2159 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | selrange | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | tt_setup_repair | 5.4 | repair_TNS best 8595.85 last 8595.85 rows 1132 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-2589802 | kv3_pv_v4e | 3_3_place_gp | 1.4 | overflow best 0.0997 last 0.0997 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4n-3811960 | kv3_pv_v4n | 3_3_place_gp | 0.8 | overflow best 0.243 last 0.2719 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3613373 | kv3_pv_v6n | 3_3_place_gp | 0.9 | overflow best 0.1661 last 0.1661 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-753936 | serdes__t12 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-525451 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-base-2746442 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | so_742884_ff_46935 | so_742884_ff_46935 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_742884_tt_46935 | so_742884_tt_46935 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_865241_ff_97447 | so_865241_ff_97447 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_865241_tt_97447 | so_865241_tt_97447 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbf_q00__cl1b5a6458-3007235 | cbf_q00 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-3911512 | cbf_q00_s2 | 3_4_place_resized | 1.3 | last meaningful line 0.3 h ago (31/31 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5662/5662 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551-1976690 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.4857 last 0.4857 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2037987 | cbx_q10 | 2_1_floorplan | 0.2 | repair_Viol best 4612 last 4612 rows 658 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-1729834 | col_h10_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3691 last 0.391 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | tt_setup_repair | 5.7 | repair_Violations best 3069 last 3069 rows 11 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2009125 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7341 last 0.7341 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-1884073 | col_h9_r0_p5__t1 | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1770853 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.4561 last 0.4576 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 66991.3 last 66991.3 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1628620 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.4334 last 0.4341 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | tt_setup_repair | 0.5 | repair_TNS best 142562 last 142562 rows 130 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-1633769 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.36 last 0.369 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-1723724 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3958 last 0.419 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5488/5488 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-1993078 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.5133 last 0.5133 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-2138224 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3467 last 0.3467 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-1437020 | dsdv_slice_lepw_mu_LP__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.3667 last 0.3667 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_hgi_v8-3091021 | kv3_hgi_v8 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_3_place_gp | 5.2 | overflow best 0.099 last 0.099 rows 48 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (5164/5164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-3949001 | kv3_pv_v2ne | 3_3_place_gp | 1.3 | overflow best 0.0993 last 0.0993 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 23.3 | last meaningful line 0.7 h ago (303/304 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 14.4 | drt_violations best 11919 last 11919 rows 2 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-626823 | sle_hc2 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 5_2_route | 5.7 | drt_violations best 15302 last 15302 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-891103 | slw_hc3 | 3_3_place_gp | 0.8 | overflow best 0.0991 last 0.0991 rows 55 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.7 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | otc-1329407-21608 | 1329407 | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | otc-2218264-6308 | 2218264 | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | otc-2218265-15533 | 2218265 | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | s81leaffp-pg-t75_court-2306314 | s81leaffp-pg-t75_court | 5_1_grt | 0.1 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.4 | last meaningful line 3.3 h ago (87/87 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 3.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-1353555-7347 | 1353555 | macros_only.clip | 0.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-2656869-3919 | 2656869 | shorts | 2.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 34.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 4.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_1_grt | 4.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 54.7 | repair_TNS best 13689.7 last 13689.7 rows 94 | before-window best 14300.1, window best 13689.7 | PROGRESS: repair_TNS improved 4.3 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | tt_setup_repair_grt | 5.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 17.0 | drt_violations best 3371 last 5227 rows 19 | before-window best 5163, window best 3371 | PROGRESS: drt_violations improved 34.7 % in window |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 19.0 | drt_violations best 6655 last 6655 rows 12 | before-window best 51764, window best 6655 | PROGRESS: drt_violations improved 87.1 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_Violations best 1362 last 1364 rows 36 | before-window best 341976, window best 1362 | PROGRESS: repair_Violations improved 99.6 % in window |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 23.5 | drt_violations best 99744 last 99744 rows 5 | before-window best 170537, window best 99744 | PROGRESS: drt_violations improved 41.5 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 18.2 | drt_violations best 5 last 5 rows 48 | before-window best 25, window best 5 | PROGRESS: drt_violations improved 80.0 % in window |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 27.9 | drt_violations best 3 last 3 rows 51 | before-window best 3, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_1_grt | 6.4 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_1_grt | 5.7 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 47.6 | drt_violations best 540 last 4050 rows 18 | before-window best 19229, window best 540 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 19.1 | drt_violations best 6520 last 24804 rows 18 | before-window best 9027, window best 6520 | PROGRESS: drt_violations improved 27.8 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 27.2 | drt_violations best 2144 last 11000 rows 18 | before-window best 4704, window best 2144 | PROGRESS: drt_violations improved 54.4 % in window |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_1_grt | 4.7 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 31.4 | drt_violations best 256151 last 256151 rows 3 | before-window best 593441, window best 256151 | PROGRESS: drt_violations improved 56.8 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 41.7 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8934) |  |

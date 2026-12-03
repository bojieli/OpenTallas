# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'UNSIGNABLE': 1, 'GRT-LABEL': 11, 'YOUNG': 207, 'NO-DATA': 6, 'KEEP': 5, 'EXCLUDED': 2, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1631533 | col_h10_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 101651 last 101651 rows 1 | before-window best 101651, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 55.2 | repair_TNS best 13504 last 13504 rows 80 | before-window best 13519.7, window best 13504 | NO-PROGRESS: repair_TNS best 13504 vs 13519.7 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3020155 | col_h10_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 109713 last 109713 rows 1 | before-window best 109713, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 176448 last 176448 rows 1 | before-window best 176448, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 132111 last 132111 rows 1 | before-window best 132111, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 172405 last 172405 rows 1 | before-window best 172405, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 28.4 | drt_violations best 3 last 3 rows 53 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 38.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 52.0 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 121200 last 121200 rows 1 | before-window best 121200, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 48.3 | drt_violations best 5 last 5 rows 44 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 38.7 | last meaningful line 14.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 14.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 57.0 | last meaningful line 24.1 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 42.2 | last meaningful line 16.0 h ago (288/1356 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 42.2 | last meaningful line 35.9 h ago (281/1364 lines) | NO-PROGRESS: no new non-iteration log line for 35.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 42.1 | last meaningful line 35.1 h ago (282/1350 lines) | NO-PROGRESS: no new non-iteration log line for 35.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 45.2 | last meaningful line 20.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 45.1 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 11.0 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:28926 -> 10:21526 | GRT-LABEL: DESIGN-FAIL: overflow 21526 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 21.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 4.6 | grt rounds 3 overflow 5:20555 -> 10:6276 -> 15:3202 | GRT-LABEL: DESIGN-FAIL: overflow 6276 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 19.8 | grt rounds 6 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: overflow 49154 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 48.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 5_1_grt | 8.9 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 24.8 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8215/8215 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 22.3 | last meaningful line 0.9 h ago (2362/3469 lines) | YOUNG: evidence 5.1 h < 6 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (2317/3361 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2606820 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 151396 last 151396 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2885733 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2300748 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2142967 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (1283/1284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 5_2_route | 7.5 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 5_2_route | 7.5 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.5 | last meaningful line 0.5 h ago (283/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | postcts_gate_FF | 4.5 | last meaningful line 0.0 h ago (947/947 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-2949856 | serdes__t16 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2630897 | sle_su_l1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (5413/5413 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | eco2-base-1401367 | eco2-base | signoff | 4.4 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | so_3561293_ff_93205 | so_3561293_ff_93205 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3561293_tt_93205 | so_3561293_tt_93205 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_2_route | 29.1 | drt_violations best 121042 last 121042 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | tt_setup_repair | 3.0 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 87585.3 last 87585.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-11237 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 31270 last 31270 rows 318 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2367246 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2452921 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-31187 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 35186.6 last 35186.6 rows 300 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2739968 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_ft__cla4a25d77-2644126 | coll_ft | 5_3_fillcell | 2.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1967961 | dsdv_slice_lepw_mus_LP__t2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-3468343 | hd_lep0N_w | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 11.5 | drt_violations best 31773 last 31773 rows 7 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t5-6116 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (288/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-2574272 | ot_s81sl_leaf__t60 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t60-56068 | ot_s81sl_leaf__t60 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (8689/8689 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2224321 | ot_s81sl_leaf__t74 | tt_setup_repair | 2.7 | repair_Viol best 60 last 60 rows 47 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t74-2311043 | ot_s81sl_leaf__t74 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (8150/8150 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | hat_gate_before_FF | 5.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2042857 | serdes__t4 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.1975 last 0.1975 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7277/7277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | tt_setup_repair | 0.9 | repair_Remaining best 49700 last 49700 rows 94 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | otc-1183628-23528 | 1183628 | shorts | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2836039-16544 | 2836039 | openroad | 0.5 | last meaningful line 0.2 h ago (104/104 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2851510-30124 | 2851510 | deck_pin | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2864715-18679 | 2864715 | openroad | 0.5 | last meaningful line 0.4 h ago (8/8 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | s81leaffp-pg-t60_strip-3010546 | s81leaffp-pg-t60_strip | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (227/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | s81leaffp-pg-t74_court-2745052 | s81leaffp-pg-t74_court | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (221/227 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 97653.3 last 97653.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-898228 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 133539 last 133539 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | tt_setup_repair | 2.5 | repair_TNS best 27101.9 last 27101.9 rows 170 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 5_1_grt | 7.7 | last meaningful line -0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1950334 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 56609 last 56609 rows 468 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-979926 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 42957.4 last 42957.4 rows 698 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (2320/3360 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_1_grt | 5.2 | repair_Remaining best 137765 last 137765 rows 14 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-hd_lep0N_w-812154 | hd_lep0N_w | hat_gate_before_TT | 3.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | 5_1_grt | 2.4 | repair_TNS best 31373.1 last 31373.1 rows 5 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-hd_spn_end-1747880 | hd_spn_end | 5_2_route | 2.6 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 2.9 | repair_Violations best 8524 last 8524 rows 57 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 7.6 | last meaningful line 2.8 h ago (318/1328 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 10.4 | last meaningful line 1.5 h ago (302/1312 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v12-999263 | kv3_pv_v12 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (7520/7520 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | 4_1_cts | 2.9 | last meaningful line 0.3 h ago (12713/12713 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (7041/7041 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | tt_setup_repair | 4.7 | repair_TNS best 2542.06 last 2542.06 rows 699 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 10.4 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | tt_setup_repair | 7.8 | repair_TNS best 96.537 last 96.537 rows 463 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 10.5 | drt_violations best 175581 last 175581 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 5_2_route | 4.7 | drt_violations best 1634 last 1634 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | abstract_exact | 4.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl1653104c-1913828 | slice_station__t30 | abstract_exact | 2.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 5_2_route | 5.3 | drt_violations best 19932 last 19932 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | 5_2_route | 5.9 | drt_violations best 19218 last 19218 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (278/1284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 5.4 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | otc-2410115-18115 | 2410115 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2411909-14210 | 2411909 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2413770-16287 | 2413770 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2414906-21304 | 2414906 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2551216-5780 | 2551216 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2553044-6284 | 2553044 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2590883-10098 | 2590883 | openroad | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2652059-21646 | 2652059 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3187531-32749 | 3187531 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-3791711 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 28.2 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | pregrt_ff_hold | 6.5 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | abstract_exact | 19.3 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-2561718 | sle_fw_v1 | 3_3_place_gp | 1.0 | overflow best 0.2047 last 0.2047 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v2__cle312294d-2552625 | slw_fe_v2 | 3_3_place_gp | 1.0 | overflow best 0.0994 last 0.0994 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 3.0 h ago (96/96 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-141390-31802 | 141390 | a2b33d536cea | 0.2 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-274798-16141 | 274798 | a2b33d536cea | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-285123-26240 | 285123 | a2b33d536cea | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-429447-15985 | 429447 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-455234-27054 | 455234 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-467044-22643 | 467044 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-469972-7266 | 469972 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-475292-4993 | 475292 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-483817-24058 | 483817 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-483884-15795 | 483884 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-492179-24777 | 492179 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-494889-23280 | 494889 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-494890-27586 | 494890 | cec1348818e9 | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3024227 | cbn_q01 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1560/1560 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 50370.2 last 50370.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3696470 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 6799.44 last 6799.44 rows 88 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-686244 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-809441 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2793890 | col_h9_r1__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 161870 last 161870 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3809684 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 157537 last 157537 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 14251.7 last 14251.7 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_1_grt | 6.6 | last meaningful line 0.1 h ago (3485/3517 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (3618/3650 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1773245 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.4437 last 0.4437 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-1624973 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1536 last 0.1536 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p2-2861305 | kv3_hg_v1p2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2936511 | kv3_hg_v1p3__r838481cd7 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-2242888 | kv3_hg_v1p3__r8c662a835 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (536/536 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1898635 | kv3_hg_v1p4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7017 last 0.7748 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-2746809 | kv3_hg_v1p5 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-2646806 | kv3_hg_v3 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 5.6 | last meaningful line 0.8 h ago (309/1317 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 4_1_cts | 0.6 | last meaningful line 0.3 h ago (5422/5422 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1577900 | serdes__t15 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t18-1031286 | slice_station__t18 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2715318 | slw_fe_v1 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2400559 | slw_fw_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2534200-12059 | 2534200 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (1268/1268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2582687-25603 | 2582687 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1057166 | col_h10_r0_p4__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4049/4049 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1673209 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3559 last 3559 rows 202 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 5.8 | drt_violations best 9219 last 9219 rows 7 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1362684 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-1610965 | hd_host_e | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2404/2404 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | tt_setup_repair | 0.6 | repair_Viol best 268 last 268 rows 69 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 11.9 | last meaningful line 0.5 h ago (2153/2179 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| epyc9 | dpkit-kv3_hub_Eo-915809 | kv3_hub_Eo | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | tt_setup_repair | 5.9 | repair_TNS best 6396.98 last 6396.98 rows 1343 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3613373 | kv3_pv_v6n | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 5.2 | drt_violations best 261083 last 261083 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-753936 | serdes__t12 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6625/6625 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-525451 | svc_lo_dsdv_svc_rs__t2 | synth_odb_v | 0.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-2746442 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-1461240-31681 | 1461240 | signoff | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (5857/5857 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551-1976690 | cbx_q10 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2037987 | cbx_q10 | 3_3_place_gp | 0.7 | overflow best 0.2698 last 0.2698 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2824699 | col_h10_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 8025.61 last 8025.61 rows 113 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 30404.8 last 30404.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.8 | overflow best 0.4261 last 0.4261 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 157329 last 157329 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2009125 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 | overflow best 0.3545 last 0.3545 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-1884073 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.8 | overflow best 0.4714 last 0.4728 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2362232 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 12091.2 last 12091.2 rows 217 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-1510390 | col_h9_r1__t1 | tt_setup_repair | 1.0 | repair_TNS best 78210.2 last 78210.2 rows 300 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-1437020 | dsdv_slice_lepw_mu_LP__t2 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 3_3_place_gp | 5.7 | overflow best 0.099 last 0.099 rows 48 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (5494/5494 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-3949001 | kv3_pv_v2ne | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (10856/10856 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 23.8 | last meaningful line 0.5 h ago (305/306 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 14.9 | drt_violations best 6914 last 6914 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (6025/6025 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | 6_report | 6.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 6.2 | last meaningful line 2.5 h ago (86/86 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | otc-937820-8355 | 937820 | 1dd595852586 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-937828-9589 | 937828 | 1dd595852586 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-948094-11915 | 948094 | 1dd595852586 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-958202-12175 | 958202 | 1dd595852586 | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | s81leaffp-pg-t75_court-2306314 | s81leaffp-pg-t75_court | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2452852 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | 5_2_route | 7.9 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1166/1166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 6.9 | last meaningful line 3.8 h ago (87/87 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | pregrt_ff_hold | 4.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-hd_lep0N-3073498 | hd_lep0N | 3_3_place_gp | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-hd_lep0N_w-3552000 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 35.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | pregrt_ff_hold | 4.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_1_grt | 5.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cld01bb4ae-2775713 | col_h10_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 28 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 28.8 | drt_violations best 7939 last 7939 rows 7 | before-window best 184221, window best 7939 | PROGRESS: drt_violations improved 95.7 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-4112243 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | 5_1_grt | 6.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 17.5 | drt_violations best 3371 last 5227 rows 19 | before-window best 4950, window best 3371 | PROGRESS: drt_violations improved 31.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 19.7 | drt_violations best 4675 last 4675 rows 14 | before-window best 37118, window best 4675 | PROGRESS: drt_violations improved 87.4 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_1_grt | 5.2 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 24.2 | drt_violations best 97102 last 97102 rows 6 | before-window best 170537, window best 97102 | PROGRESS: drt_violations improved 43.1 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 18.9 | drt_violations best 5 last 5 rows 48 | before-window best 9, window best 5 | PROGRESS: drt_violations improved 44.4 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 28.6 | drt_violations best 107177 last 107177 rows 2 | before-window best 362482, window best 107177 | PROGRESS: drt_violations improved 70.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2121824 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 48.1 | drt_violations best 540 last 805 rows 19 | before-window best 19229, window best 540 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 19.6 | drt_violations best 6520 last 24804 rows 18 | before-window best 7952, window best 6520 | PROGRESS: drt_violations improved 18.0 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3213039 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-1457428 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-1938806 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 27.7 | drt_violations best 2144 last 11000 rows 18 | before-window best 4704, window best 2144 | PROGRESS: drt_violations improved 54.4 % in window |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 31.9 | drt_violations best 256151 last 256151 rows 3 | before-window best 593441, window best 256151 | PROGRESS: drt_violations improved 56.8 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 42.2 | drt_violations best 4307 last 9148 rows 19 | before-window best 4307, window best 9148 | PROGRESS: drt_violations: falling inside the active iteration (9148 -> 8934) |  |

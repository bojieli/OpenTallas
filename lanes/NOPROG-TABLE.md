# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 16:31 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'GRT-STUCK': 1, 'GRT-LABEL': 14, 'YOUNG': 189, 'NO-DATA': 5, 'KEEP': 9, 'EXCLUDED': 1, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 10.3 | last meaningful line 7.0 h ago (284/1318 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 34.2 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 44.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 58.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 54.3 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 25.3 | drt_violations best 6520 last 6729 rows 22 | before-window best 6520, window best 6729 | NO-PROGRESS: drt_violations best 6729 vs 6520 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-ROWS-R2-LEAF decide |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 44.4 | last meaningful line 19.9 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 19.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 33.4 | drt_violations best 2144 last 2807 rows 21 | before-window best 2144, window best 2807 | NO-PROGRESS: drt_violations best 2807 vs 2144 before window: < 2 % in 6 h | CANCELLED |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2795477 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 133539 last 133539 rows 1 | before-window best 133539, window best 133539 | NO-PROGRESS: repair_TNS best 133539 vs 133539 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 47.9 | drt_violations best 4307 last 7209 rows 20 | before-window best 4307, window best 7209 | NO-PROGRESS: drt_violations best 7209 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 47.9 | last meaningful line 21.7 h ago (288/1364 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 47.9 | last meaningful line 40.5 h ago (281/1367 lines) | NO-PROGRESS: no new non-iteration log line for 40.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 47.9 | last meaningful line 39.7 h ago (282/1354 lines) | NO-PROGRESS: no new non-iteration log line for 39.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 51.0 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 50.8 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:22901 -> 10:21929 | GRT-LABEL: DESIGN-FAIL: overflow 21929 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 12.9 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 5_1_grt | 9.4 | grt rounds 5 overflow 5:110715 -> 10:2142 -> 15:1813 -> 20:1797 -> 25:2136 | GRT-LABEL: DESIGN-FAIL: overflow 2142 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 5_1_grt | 8.1 | grt rounds 4 overflow 5:109967 -> 10:2144 -> 15:1817 -> 20:1793 | GRT-LABEL: DESIGN-FAIL: overflow 2144 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 25.5 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.6 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 13.3 | grt rounds 2 overflow 5:39454 -> 10:40675 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 16.1 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: overflow 60412 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 54.6 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 9.7 | grt rounds 3 overflow 5:106268 -> 10:3579 -> 15:2526 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 4.9 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-2541082 | cbn_q01 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (73734/73734 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 9.7 | drt_violations best 5139 last 5139 rows 4 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | hat_gate_before_FF | 4.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | tt_setup_repair | 3.4 | repair_TNS best 15571.4 last 15571.4 rows 89 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | tt_setup_repair | 3.2 | repair_TNS best 39853.1 last 39853.1 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 13560.8 last 13560.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.1 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 60.9 | repair_TNS best 12435 last 12435 rows 96 | YOUNG: evidence 1.7 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/93 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 8729.81 last 8729.81 rows 258 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 74296.3 last 74296.3 rows 315 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (3552/3584 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 105852 last 105852 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 102284 last 102284 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 3692.17 last 3692.17 rows 209 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1887637 | kv3_hgi | 3_3_place_gp | 0.4 | overflow best 0.3118 last 0.3118 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Eo-1210442 | kv3_hub_Eo | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1954834 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1932662 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.4 | overflow best 0.5533 last 0.5533 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 10.3 | drt_violations best 169172 last 169172 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (5856/5856 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | hat_gate_after_TT | 3.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_2_route | 4.2 | drt_violations best 13107 last 13107 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (5710/5710 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_1_grt | 7.5 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 9.7 | drt_violations best 16436 last 16436 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (476/476 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 9.0 | last meaningful line 0.7 h ago (1288/2296 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5183/5183 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.8 | repair_TNS best 23305 last 23305 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | tt_setup_repair | 3.4 | repair_TNS best 2029.73 last 2029.73 rows 103 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 11.3 | last meaningful line 0.5 h ago (308/309 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2781684 | serdes__t4 | pregrt_ff_hold | 2.2 | repair_TNS best 7163.05 last 7163.05 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (1925/1934 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 4_1_cts | 1.6 | last meaningful line -0.0 h ago (5653/5654 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 4.5 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_2_route | 6.5 | drt_violations best 70790 last 70790 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_2_route | 6.9 | drt_violations best 33391 last 33391 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2143036 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (97/97 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | eco2-base-672733 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1452420-7182 | 1452420 | openroad | 0.6 | last meaningful line 0.3 h ago (104/104 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2096351-32281 | 2096351 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2120090-12181 | 2120090 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2424827-30270 | 2424827 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2128293_pg_38502 | so_2128293_pg_38502 | pg_check | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 8.2 | repair_Remaining best 210927 last 210927 rows 40 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 8.3 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_2_route | 8.3 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 284 last 284 rows 12 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 8.3 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 757 last 757 rows 8 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 246 last 246 rows 13 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_2_route | 8.7 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | abstract_exact | 8.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | pregrt_ff_hold | 8.6 | repair_TNS best 29530.9 last 29530.9 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 8.4 | drt_violations best 3 last 3 rows 39 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | ot-fslew-rerun-2146119 | ot-fslew-rerun | 4_1_cts | 1.2 | repair_Violations best 361 last 617 rows 15 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | otc-1195991-6189 | 1195991 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-1198242-16649 | 1198242 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-1344335-6882 | 1344335 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1347023-1875 | 1347023 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1347833-12480 | 1347833 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1349687-765 | 1349687 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1395063-7010 | 1395063 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1397927-12730 | 1397927 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1399864-21622 | 1399864 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-943752-196 | 943752 | openroad | 1.5 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 3_5_place_dp | 3.8 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3167795-5001 | 3167795 | 413511afc429 | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3267177-15090 | 3267177 | 413511afc429 | 0.2 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3272973-12180 | 3272973 | 3dd80461ccd5 | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3337582-13763 | 3337582 | 3dd80461ccd5 | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3339925-4677 | 3339925 | 3dd80461ccd5 | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3349027-17381 | 3349027 | 3dd80461ccd5 | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3432340-17598 | 3432340 | 3dd80461ccd5 | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3491644-25734 | 3491644 | 3dd80461ccd5 | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3578533-5393 | 3578533 | 3dd80461ccd5 | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3582580-17822 | 3582580 | 3dd80461ccd5 | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | postcts_gate_FF | 6.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 67335.7 last 67335.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1206882 | col_h9_r0_p6__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1525167 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 929 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 9.9 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 9.8 | last meaningful line 0.5 h ago (1290/1291 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 104496 last 104496 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 177 last 177 rows 30 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 102280 last 102280 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 11.9 | drt_violations best 2934 last 2934 rows 4 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1126671 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1676525 | kv3_hgi_v3 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | tt_setup_repair_grt | 11.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_1_grt | 6.6 | last meaningful line 0.5 h ago (1927/1944 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.6 | overflow best 0.2996 last 0.338 rows 439 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (6140/6140 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | postcts_gate_FF | 5.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-r0-1455378 | eco2-r0 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | eco2-v2-1510093 | eco2-v2 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 100729 last 100729 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 281.415 last 281.415 rows 78 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 13639.5 last 13639.5 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (7357/7357 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 2679.19 last 2679.19 rows 253 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 10.9 | drt_violations best 22092 last 22092 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 33003.5 last 33003.5 rows 329 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | tt_setup_repair_grt | 4.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.1 h ago (1280/2284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | tt_setup_repair_grt | 6.4 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3353616 | kv3_hgi_v3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8958 last 0.8958 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 17.6 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.8144 last 0.8144 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-2641744 | kv3_pv_v2 | 3_3_place_gp | 0.7 | overflow best 0.4926 last 0.4926 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1375830 | kv3_pv_v6ne | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3179909 | serdes__t3 | 2_3_floorplan_tapcell | 0.5 | last meaningful line -0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3473650 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.3 | last meaningful line 0.8 h ago (84/84 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.7502 last 0.7502 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3439366 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3863885-17590 | 3863885 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 6.7 | last meaningful line 0.5 h ago (282/1292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | tt_setup_repair_grt | 4.1 | repair_Remaining best 67913 last 67913 rows 163 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.3 h ago (1276/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | tt_setup_measure | 6.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (1293/1293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (1213/1213 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (1217/1217 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | tt_setup_repair | 5.6 | repair_TNS best 7126.12 last 7126.12 rows 187 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | tt_setup_repair | 6.7 | repair_TNS best 2082.14 last 2082.14 rows 224 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 1.8 h ago (73/94 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5929/5929 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (1068/1068 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6540/6540 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 24322.1 last 24322.1 rows 448 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 24753.3 last 24753.3 rows 424 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1287/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 3.7 | repair_Violations best 1211 last 1211 rows 11 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 6.5 | last meaningful line 1.0 h ago (284/1294 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (7271/7271 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair | 3.8 | repair_TNS best 601.494 last 601.494 rows 364 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.4 | repair_TNS best 1.10432e+06 last 1.10432e+06 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.3 h < 2.5 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | tt_setup_repair | 3.9 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 5.3 | last meaningful line 0.1 h ago (5703/5703 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 6.5 | last meaningful line 0.1 h ago (2117/2152 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 5.3 | last meaningful line 0.2 h ago (7316/7316 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (279/1287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 62.7 |  | NO-DATA: no log found |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 2.6 | last meaningful line 2.5 h ago (3/3 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | tt_setup_repair | 3.5 | repair_TNS best 5599.27 last 5599.27 rows 476 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_Violations best 791 last 791 rows 14 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 164 last 187 rows 22 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3627308 | kv3_hg_v1__r889141819 | 3_3_place_gp | 0.7 | overflow best 0.1994 last 0.1994 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-3682148 | kv3_hg_v1__r8dffc461a | 3_3_place_gp | 0.7 | overflow best 0.3199 last 0.3199 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-3885069 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 0.6 | overflow best 0.5863 last 0.5863 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p5-3967372 | kv3_hg_v1p5 | 3_3_place_gp | 0.6 | overflow best 0.6474 last 0.6474 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-3520894 | kv3_hgi_v1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3516072 | kv3_hgi_v4 | 3_3_place_gp | 0.8 | overflow best 0.1974 last 0.2372 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2170643 | kv3_pc | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-2322557 | kv3_pc | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-596167 | kv3_pc_v1 | 3_5_place_dp | 2.7 | last meaningful line 0.3 h ago (60/60 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_838625_ff_19773 | so_838625_ff_19773 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838625_tt_19773 | so_838625_tt_19773 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838660_ff_32640 | so_838660_ff_32640 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838660_tt_32640 | so_838660_tt_32640 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838680_ff_62 | so_838680_ff_62 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838680_tt_62 | so_838680_tt_62 | sta | 0.1 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838753_ff_59633 | so_838753_ff_59633 | sta | 0.1 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838753_tt_59633 | so_838753_tt_59633 | sta | 0.1 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838787_ff_70883 | so_838787_ff_70883 | sta | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838787_tt_70883 | so_838787_tt_70883 | sta | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838789_ff_10184 | so_838789_ff_10184 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838789_tt_10184 | so_838789_tt_10184 | sta | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838952_ff_52944 | so_838952_ff_52944 | sta | 0.1 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_838952_tt_52944 | so_838952_tt_52944 | sta | 0.1 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_839000_ff_13394 | so_839000_ff_13394 | sta | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_839000_tt_13394 | so_839000_tt_13394 | sta | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 10.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 5.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-1439413-3650 | 1439413 | openroad | 0.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 40.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 11.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | hat_gate_before_FF | 10.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 11.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_2_route | 7.2 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 18.2 | drt_violations best 16 last 16 rows 49 | before-window best 133059, window best 16 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_1_grt | 5.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 34.8 | drt_violations best 114 last 114 rows 34 | before-window best 7939, window best 114 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-hd_lep0N_w-1842501 | hd_lep0N_w | tt_setup_repair_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 23.5 | drt_violations best 2904 last 2904 rows 24 | before-window best 3371, window best 2904 | PROGRESS: drt_violations improved 13.9 % in window |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 8.6 | repair_TNS best 0 last 0 rows 450 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 34.0 | last meaningful line 1.0 h ago (302/303 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | tt_setup_repair | 6.6 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3925051 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 6.4 | last meaningful line 0.1 h ago (5723/5723 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 53.9 | drt_violations best 4 last 4 rows 52 | before-window best 540, window best 4 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 11.5 | drt_violations best 1718 last 1718 rows 15 | before-window best 9758, window best 1718 | PROGRESS: drt_violations improved 82.4 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 11.0 | drt_violations best 98737 last 98737 rows 4 | before-window best 261083, window best 98737 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (12393/12393 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 6.5 | last meaningful line 0.0 h ago (5979/5979 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 37.7 | drt_violations best 169032 last 169032 rows 5 | before-window best 256151, window best 169032 | PROGRESS: drt_violations improved 34.0 % in window |  |

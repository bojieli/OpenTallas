# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'GRT-STUCK': 1, 'GRT-LABEL': 18, 'YOUNG': 180, 'NO-DATA': 18, 'KEEP': 10, 'EXCLUDED': 1, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 10.1 | last meaningful line 6.8 h ago (284/1318 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4108074 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 33.9 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 44.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 57.5 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 53.8 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 19853.2 last 19853.2 rows 1 | before-window best 19853.2, window best 19853.2 | NO-PROGRESS: repair_TNS best 19853.2 vs 19853.2 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2535346 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 162002 last 162002 rows 1 | before-window best 162002, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3480691 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 44.2 | last meaningful line 19.6 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 19.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2309590 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 36408.3 last 36408.3 rows 1 | before-window best 36408.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2246191 | col_h9_r2__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1617723 | col_h9_r2__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2795477 | col_h9_r0_p3__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 133539 last 133539 rows 1 | before-window best 133539, window best 133539 | NO-PROGRESS: repair_TNS best 133539 vs 133539 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 47.7 | drt_violations best 4307 last 7209 rows 20 | before-window best 4307, window best 7209 | NO-PROGRESS: drt_violations best 7209 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 47.7 | last meaningful line 21.5 h ago (288/1364 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 47.7 | last meaningful line 40.3 h ago (281/1367 lines) | NO-PROGRESS: no new non-iteration log line for 40.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 47.6 | last meaningful line 39.5 h ago (282/1354 lines) | NO-PROGRESS: no new non-iteration log line for 39.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 50.7 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 50.6 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:22901 -> 10:21929 | GRT-LABEL: DESIGN-FAIL: overflow 21929 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:2837 -> 10:2761 | GRT-LABEL: DESIGN-FAIL: overflow 2761 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-945883 | col_h9_r0_p3__t1 | 5_1_grt | 9.1 | grt rounds 5 overflow 5:110715 -> 10:2142 -> 15:1813 -> 20:1797 -> 25:2136 | GRT-LABEL: DESIGN-FAIL: overflow 2142 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 5_1_grt | 7.8 | grt rounds 4 overflow 5:109967 -> 10:2144 -> 15:1817 -> 20:1793 | GRT-LABEL: DESIGN-FAIL: overflow 2144 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 25.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 13.1 | grt rounds 2 overflow 5:39454 -> 10:40675 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 15.9 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: overflow 60412 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 54.3 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 9.2 | grt rounds 3 overflow 5:106268 -> 10:3579 -> 15:2526 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 11.1 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 6.1 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 4.6 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:28008 -> 10:1978 | GRT-LABEL: DESIGN-FAIL: overflow 1978 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | postcts_gate_TT | 7.0 | last meaningful line 0.1 h ago (1149/1149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 5_2_route | 7.0 | drt_violations best 3882 last 3882 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 9.4 | drt_violations best 15172 last 15172 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (3523/3555 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | tt_setup_repair | 3.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 13560.8 last 13560.8 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7473/7473 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 60.7 | repair_TNS best 12435 last 12435 rows 99 | YOUNG: evidence 1.5 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 25429 last 25429 rows 123 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 119837 last 119837 rows 181 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 105852 last 105852 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 102284 last 102284 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 39373.4 last 39373.4 rows 32 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1887637 | kv3_hgi | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (486/486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-1210442 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7818 last 0.829 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1954834 | kv3_pv_v4ne | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1932662 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8627 last 0.8736 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 10.0 | drt_violations best 169172 last 169172 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5556/5556 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_2_route | 4.0 | drt_violations best 13107 last 13107 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (5679/5679 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-1025661-2-iter0_digest | ot-rb-1025661-2-iter0_digest | iter0_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (1200/1200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 9.4 | drt_violations best 72525 last 72525 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 8.7 | last meaningful line 0.5 h ago (1288/2294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.1 h ago (72/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.3 h ago (72/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-1298693 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.5 | repair_TNS best 23305 last 23305 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1842501 | hd_lep0N_w | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (2066/2066 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | tt_setup_repair | 3.2 | repair_TNS best 3666.9 last 3666.9 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 11.1 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2781684 | serdes__t4 | tt_setup_repair | 1.9 | repair_Viol best 15 last 15 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 5.9 | repair_TNS best 261.633 last 261.633 rows 10 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_2_route | 6.2 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_2_route | 6.6 | drt_violations best 33391 last 33391 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2143036 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (97/97 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | eco2-base-672733 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-1452420-7182 | 1452420 | openroad | 0.4 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2648798-8713 | 2648798 | shorts | 2.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-472997-20012 | 472997 | openroad | 0.9 | last meaningful line 0.3 h ago (2013/2013 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-602722-20962 | 602722 | openroad | 0.8 | last meaningful line 0.5 h ago (104/104 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-652013-25885 | 652013 | openroad | 0.8 | last meaningful line 0.3 h ago (104/104 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (1284/2317 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | postcts_gate_FF | 8.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 10.7 | drt_violations best 1418 last 1418 rows 8 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 10.8 | drt_violations best 2934 last 2934 rows 4 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 10.7 | drt_violations best 757 last 757 rows 8 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_2_route | 8.4 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-2385375 | hd_serdes | abstract_exact | 7.9 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 8.4 | repair_TNS best 3.437 last 3.437 rows 378 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | pregrt_ff_hold | 8.4 | repair_TNS best 29530.9 last 29530.9 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 8.1 | drt_violations best 9 last 9 rows 27 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | ot-fslew-rerun-2146119 | ot-fslew-rerun | 4_1_cts | 0.9 | repair_Violations best 221 last 271 rows 116 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | otc-3005818-12567 | 3005818 | openroad | 0.7 | last meaningful line 0.2 h ago (2013/2013 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-425502-27313 | 425502 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-427576-21360 | 427576 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-462573-2009 | 462573 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-463637-6737 | 463637 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-467190-24066 | 467190 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-478517-25206 | 478517 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-480825-12990 | 480825 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-483580-12048 | 483580 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-943752-196 | 943752 | openroad | 1.2 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | clandlib_qc_0ec104da_corr_tt | clandlib_qc_0ec104da_corr_tt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | clandlib_qc_7ff9d504_corr_tt | clandlib_qc_7ff9d504_corr_tt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1761745 | col_h10_r1__t1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3725503 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 1.3 h ago (90/90 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2291558-7907 | 2291558 | c8e36705342e | 0.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2296584-2641 | 2296584 | c8e36705342e | 0.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2510608-19076 | 2510608 | c8e36705342e | 0.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2643973-32703 | 2643973 | c8e36705342e | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2715093-18095 | 2715093 | c8e36705342e | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2807462-17222 | 2807462 | c8e36705342e | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2832936-10520 | 2832936 | c8e36705342e | 0.2 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2980311-21487 | 2980311 | c8e36705342e | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3033597-26684 | 3033597 | c8e36705342e | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3072330-4037 | 3072330 | c8e36705342e | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_4094811_ff_39244 | so_4094811_ff_39244 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_4094811_tt_39244 | so_4094811_tt_39244 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_4094949_ff_10479 | so_4094949_ff_10479 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_4094949_tt_10479 | so_4094949_tt_10479 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | clandlib_qc_b25a6e1c_corr_tt | clandlib_qc_b25a6e1c_corr_tt | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | postcts_gate_TT | 5.6 | last meaningful line 0.0 h ago (726/726 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 67335.7 last 67335.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | tt_setup_repair | 6.1 | repair_TNS best 3283.97 last 3283.97 rows 596 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3925051 | col_h9_r1__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4031275 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 9.4 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 9.3 | drt_violations best 104496 last 104496 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | tt_setup_repair_grt | 5.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 184 last 184 rows 16 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3983856 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 11.4 | drt_violations best 23810 last 23810 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1676525 | kv3_hgi_v3 | 3_3_place_gp | 0.7 | overflow best 0.2795 last 0.2795 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (1927/1933 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.1 | overflow best 0.2996 last 0.5352 rows 331 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | pregrt_ff_hold | 5.5 | repair_TNS best 4128.46 last 4128.46 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 5.3 | last meaningful line 0.2 h ago (6133/6133 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | postcts_gate_TT | 5.4 | last meaningful line 0.2 h ago (42781/42781 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | tt_setup_measure_grt | 5.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 4_1_cts | 5.9 | last meaningful line 0.2 h ago (5559/5559 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3473439 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 1.3 | repair_Viol best 4032 last 4032 rows 1112 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | eco2-r0-1455378 | eco2-r0 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | eco2-v2-1510093 | eco2-v2 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2534307_ff_50938 | so_2534307_ff_50938 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2534307_tt_50938 | so_2534307_tt_50938 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2534529_ff_96169 | so_2534529_ff_96169 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2534529_tt_96169 | so_2534529_tt_96169 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 100729 last 100729 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 14157.9 last 14157.9 rows 329 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 13639.5 last 13639.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7097/7097 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 24621 last 24621 rows 121 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2950392 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4319 last 0.4319 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3193192 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | overflow best 0.5144 last 0.5144 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 10.7 | drt_violations best 22092 last 22092 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 77219.2 last 77219.2 rows 147 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r81da466fe-719567 | kv3_hg_v1p3__r81da466fe | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3353616 | kv3_hgi_v3 | 2_1_floorplan | 0.1 | repair_Viol best 1096 last 1096 rows 902 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 17.4 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7172 last 0.7172 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-2641744 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4716 last 0.4716 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1375830 | kv3_pv_v6ne | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | pregrt_ff_hold | 4.3 | repair_TNS best 47015.1 last 47015.1 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3179909 | serdes__t3 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 6.0 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3473650 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.1 | last meaningful line 0.5 h ago (84/84 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3439366 | svc_lo_dsdv_svc_rs__t2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2890485-16599 | 2890485 | openroad | 0.3 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3233988-1952 | 3233988 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2287175_pg_44327 | so_2287175_pg_44327 | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | clandlib_qc_0abf78b1_orig_tt | clandlib_qc_0abf78b1_orig_tt | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | pregrt_ff_hold | 3.5 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 8.3 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | tt_setup_repair | 6.1 | repair_TNS best 2255.45 last 2255.45 rows 73 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (540/540 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | tt_setup_repair | 5.1 | repair_TNS best 49034.4 last 49034.4 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | tt_setup_repair | 6.2 | repair_TNS best 13460.4 last 13460.4 rows 56 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 1.3 h ago (73/88 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (636/636 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 47080.4 last 47080.4 rows 244 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 49388.8 last 49388.8 rows 236 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4962/4962 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 3.2 | repair_TNS best 25543.2 last 25543.2 rows 11 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 6.0 | last meaningful line 0.5 h ago (284/1291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (7242/7242 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | pregrt_ff_hold | 5.0 | repair_TNS best 30152 last 30152 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair | 3.3 | repair_TNS best 635.974 last 635.974 rows 225 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | tt_setup_repair | 7.9 | repair_Violations best 727 last 727 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | tt_setup_repair | 7.6 | last meaningful line -0.0 h ago (1560/1560 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (5829/5829 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (5650/5650 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (2055/2109 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (7270/7270 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 62.2 |  | NO-DATA: no log found |  |
| intel1 | otc-1611917-6900 | 1611917 | b14bbe8d43a6 | 1.5 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | otc-1638821-8699 | 1638821 | b14bbe8d43a6 | 1.5 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 2.1 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | so_3340525_pg_68677 | so_3340525_pg_68677 | pg_check | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | so_3438668_pg_9412 | so_3438668_pg_9412 | pg_check | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | tt_setup_repair | 3.3 | repair_TNS best 6807.81 last 6807.81 rows 337 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 13049.3 last 13049.3 rows 130 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 10.7 | drt_violations best 164 last 164 rows 16 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3627308 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.0989 last 0.0989 rows 43 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-3682148 | kv3_hg_v1__r8dffc461a | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2267 last 0.2267 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-3885069 | kv3_hg_v1p3__r8c662a835 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.735 last 0.7617 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p5-3967372 | kv3_hg_v1p5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7412 last 0.7412 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-3520894 | kv3_hgi_v1 | 3_3_place_gp | 0.5 | overflow best 0.222 last 0.2352 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v4-3516072 | kv3_hgi_v4 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2170643 | kv3_pc | 3_3_place_gp | 1.2 | overflow best 0.1593 last 0.1593 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4068297 | kv3_pc | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-2322557 | kv3_pc | 3_3_place_gp | 1.1 | overflow best 0.2012 last 0.2012 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1342/1342 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-596167 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.2 h ago (60/60 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 9.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 5.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-1439413-3650 | 1439413 | openroad | 0.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-784564-25675 | 784564 | openroad | 0.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 40.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 11.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_1_grt | 9.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 10.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 18.0 | drt_violations best 16 last 16 rows 26 | before-window best 133059, window best 16 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 34.5 | drt_violations best 117 last 117 rows 32 | before-window best 8436, window best 117 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 23.3 | drt_violations best 2904 last 2904 rows 24 | before-window best 3371, window best 2904 | PROGRESS: drt_violations improved 13.9 % in window |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_2_route | 16.0 | drt_violations best 5754 last 5754 rows 10 | before-window best 175581, window best 5754 | PROGRESS: drt_violations improved 96.7 % in window |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 33.7 | last meaningful line 1.3 h ago (300/301 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | pregrt_ff_hold | 5.3 | repair_Violations best 19 last 19 rows 115 | before-window best 371538, window best 19 | PROGRESS: repair_Violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 34.1 | drt_violations best 17107 last 17107 rows 10 | before-window best 362482, window best 17107 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 53.6 | drt_violations best 4 last 4 rows 52 | before-window best 540, window best 4 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 11.3 | drt_violations best 2810 last 2810 rows 14 | before-window best 9758, window best 2810 | PROGRESS: drt_violations improved 71.2 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_1_grt | 4.4 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 25.1 | drt_violations best 6520 last 7296 rows 21 | before-window best 6520, window best 7296 | PROGRESS: drt_violations: falling inside the active iteration (7296 -> 7076) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 10.7 | drt_violations best 98737 last 98737 rows 4 | before-window best 261083, window best 98737 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | 5_1_grt | 3.6 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 6.1 | last meaningful line 0.2 h ago (11698/11698 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 4_1_cts | 3.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 32.9 | drt_violations best 2144 last 2983 rows 20 | before-window best 2144, window best 2983 | PROGRESS: drt_violations: falling inside the active iteration (2983 -> 2888) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 37.4 | drt_violations best 169032 last 169032 rows 5 | before-window best 256151, window best 169032 | PROGRESS: drt_violations improved 34.0 % in window |  |

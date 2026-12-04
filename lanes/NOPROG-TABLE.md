# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 15, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 174, 'NO-DATA': 20, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 10.6 | last meaningful line 7.3 h ago (284/1319 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 34.4 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best 3 | NO-PROGRESS: drt_violations best 3 vs 3 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 44.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 58.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 54.5 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | tt_setup_repair_grt | 11.9 | repair_Violations best 357 last 641 rows 14 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -338.43 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 25.6 | drt_violations best 6520 last 6729 rows 22 | before-window best 6520, window best 6729 | NO-PROGRESS: drt_violations best 6729 vs 6520 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-ROWS-R2-LEAF decide |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 44.7 | last meaningful line 20.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1362611 | col_h9_r1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2795477 | col_h9_r0_p3__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 133539 last 133539 rows 1 | before-window best 133539, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 48.2 | drt_violations best 4307 last 7209 rows 20 | before-window best 4307, window best 7209 | NO-PROGRESS: drt_violations best 7209 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 48.2 | last meaningful line 21.9 h ago (288/1364 lines) | NO-PROGRESS: no new non-iteration log line for 21.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 48.2 | last meaningful line 40.7 h ago (281/1367 lines) | NO-PROGRESS: no new non-iteration log line for 40.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 48.1 | last meaningful line 39.9 h ago (282/1354 lines) | NO-PROGRESS: no new non-iteration log line for 39.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 51.2 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 51.1 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_1_grt | 8.1 | grt rounds 2 overflow 5:22901 -> 10:21929 | GRT-LABEL: DESIGN-FAIL: overflow 21929 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:40405 -> 10:39218 | GRT-LABEL: DESIGN-FAIL: overflow 39218 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 5_1_grt | 8.3 | grt rounds 5 overflow 5:109967 -> 10:2144 -> 15:1817 -> 20:1793 -> 25:2232 | GRT-LABEL: DESIGN-FAIL: overflow 2144 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 25.8 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 13.6 | grt rounds 2 overflow 5:39454 -> 10:40675 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 16.4 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: overflow 60412 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 54.8 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 9.9 | grt rounds 3 overflow 5:106268 -> 10:3579 -> 15:2526 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 5.1 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:1908 -> 10:1383 | GRT-LABEL: DESIGN-FAIL: overflow 1383 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 6.8 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-2541082 | cbn_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8999 last 0.8999 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | postcts_gate_FF | 7.5 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-1793233 | cbx_q10 | 6_report | 7.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 9.9 | drt_violations best 4464 last 4464 rows 17 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1281/2286 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | tt_setup_repair | 3.6 | repair_TNS best 429.553 last 429.553 rows 255 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | tt_setup_repair | 3.5 | repair_TNS best 4709.37 last 4709.37 rows 229 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 13560.8 last 13560.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | tt_setup_repair | 2.2 | repair_TNS best 23513.1 last 23513.1 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 61.2 | repair_TNS best 12435 last 12435 rows 96 | YOUNG: evidence 2.0 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 36.277 last 36.277 rows 65 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 53664.2 last 53664.2 rows 527 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 22144 last 22144 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 9.5 | drt_violations best 102284 last 102284 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 6_report | 18.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1887637 | kv3_hgi | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-1210442 | kv3_hub_Eo | 3_3_place_gp | 1.2 | overflow best 0.0974 last 0.0974 rows 121 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1954834 | kv3_pv_v4ne | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1932662 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.7 | overflow best 0.3126 last 0.4282 rows 77 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 10.5 | drt_violations best 169172 last 169172 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (5884/5884 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (5737/5737 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_1_grt | 7.7 | repair_Remaining best 462008 last 462008 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | s81cv2_old_TT_2827811_1796345083 | s81cv2_old_TT_2827811_1796345083 | 5_2_route | 0.0 | drt_violations best 102284 last 102284 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | s81cv2_old_TT_2827812_1796345083 | s81cv2_old_TT_2827812_1796345083 | 5_2_route | 0.0 | drt_violations best 22144 last 22144 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (3407/3422 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 9.9 | drt_violations best 11991 last 11991 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 9.2 | last meaningful line 1.0 h ago (1288/2298 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1842501 | hd_lep0N_w | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | tt_setup_repair | 3.7 | repair_TNS best 1017.09 last 1017.09 rows 186 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 11.6 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2781684 | serdes__t4 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 6.4 | repair_TNS best 18.635 last 18.635 rows 8 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (5787/5787 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_2_route | 6.7 | drt_violations best 70790 last 70790 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2143036 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 2.7 | last meaningful line 1.3 h ago (97/97 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | eco2-base-672733 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2096351-32281 | 2096351 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2120090-12181 | 2120090 | openroad | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2587472-26375 | 2587472 | witness_parent | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_2128293_pg_38502 | so_2128293_pg_38502 | pg_check | 0.5 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 8.5 | repair_Remaining best 68927 last 68927 rows 182 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 8.5 | last meaningful line 0.1 h ago (1280/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 98577 last 98577 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 154 last 176 rows 21 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 246 last 246 rows 13 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 168 last 192 rows 23 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | pregrt_ff_hold | 8.9 | repair_TNS best 171128 last 171128 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 8.6 | drt_violations best 2 last 2 rows 43 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | ot-fslew-rerun-2146119 | ot-fslew-rerun | 4_1_cts | 1.4 | repair_Violations best 170 last 179 rows 99 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | otc-1195991-6189 | 1195991 | openroad | 0.4 | last meaningful line 0.1 h ago (2013/2013 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-1344335-6882 | 1344335 | openroad | 0.4 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-1347023-1875 | 1347023 | openroad | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-1399864-21622 | 1399864 | openroad | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-2240212-25949 | 2240212 | openroad | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-2241551-31718 | 2241551 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-2242227-21880 | 2242227 | openroad | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-943752-196 | 943752 | openroad | 1.7 | last meaningful line 0.9 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | so_2156639_ff_35843 | so_2156639_ff_35843 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_2156639_tt_35843 | so_2156639_tt_35843 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3746352 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3746453 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3432340-17598 | 3432340 | 3dd80461ccd5 | 0.3 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3578533-5393 | 3578533 | 3dd80461ccd5 | 0.3 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3582580-17822 | 3582580 | 3dd80461ccd5 | 0.3 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3646961-3683 | 3646961 | 3dd80461ccd5 | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3680061-9843 | 3680061 | 3dd80461ccd5 | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3879087-9076 | 3879087 | 492ba67738b1 | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3946342-14330 | 3946342 | 492ba67738b1 | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4006411-22676 | 4006411 | 492ba67738b1 | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4028182-4923 | 4028182 | 492ba67738b1 | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4095888-17039 | 4095888 | 492ba67738b1 | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-col_h9_r2__t1__clce45cab5__pvf57ac-2575968 | ap-render-dpkit-col_h9_r2__t1 | dump | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | postcts_gate_FF | 6.3 | last meaningful line -0.0 h ago (38708/38708 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 67335.7 last 67335.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 83766.2 last 83766.2 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (2298/2298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1206882 | col_h9_r0_p6__t1 | 3_4_place_resized | 0.4 | repair_Remaining best 95329 last 95329 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1525167 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.238 last 0.238 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 103297 last 103297 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 108141 last 108141 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 104496 last 104496 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | 5_2_route | 12.9 | drt_violations best 175 last 186 rows 37 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 102280 last 102280 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 12.2 | drt_violations best 1047 last 1047 rows 6 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | tt_setup_repair_grt | 6.9 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.9 | overflow best 0.2996 last 0.5077 rows 497 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (6185/6185 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (1035/1035 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (203/216 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | tt_setup_repair | 6.7 | last meaningful line 0.0 h ago (462/462 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-r0-1455378 | eco2-r0 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | eco2-v2-1510093 | eco2-v2 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | s81calview_old_tt_1796344871 | s81calview_old_tt_1796344871 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | s81cv2_new_TT_2444359_1796345074 | s81cv2_new_TT_2444359_1796345074 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 100729 last 100729 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 134020 last 134020 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 13639.5 last 13639.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_Violations best 511 last 511 rows 14 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 14124 last 14124 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 24139 last 24139 rows 10 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_1_grt | 4.9 | last meaningful line -0.0 h ago (1151/1151 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_1_grt | 6.6 | last meaningful line 0.2 h ago (2318/3370 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | tt_setup_repair_grt | 6.6 | repair_Violations best 232 last 232 rows 23 | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3353616 | kv3_hgi_v3 | 3_3_place_gp | 0.6 | overflow best 0.2795 last 0.2795 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 17.9 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 2_1_floorplan | 0.3 | repair_Viol best 2755 last 2755 rows 410 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.657 last 0.657 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v2-2641744 | kv3_pv_v2 | 3_3_place_gp | 0.9 | overflow best 0.0998 last 0.0998 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (5397/5397 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3179909 | serdes__t3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.968 last 0.968 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3473650 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.6 | last meaningful line 1.0 h ago (84/84 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.2 | overflow best 0.8394 last 0.8394 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3439366 | svc_lo_dsdv_svc_rs__t2 | synth_odb_v | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_24031_pg_41677 | so_24031_pg_41677 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_24047_pg_30603 | so_24047_pg_30603 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_24080_pg_54801 | so_24080_pg_54801 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_24188_pg_14608 | so_24188_pg_14608 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_68210_ff_71607 | so_68210_ff_71607 | sta | 0.2 | last meaningful line 0.0 h ago (1723/1723 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68210_tt_71607 | so_68210_tt_71607 | sta | 0.2 | last meaningful line 0.0 h ago (2512/2512 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68295_ff_15519 | so_68295_ff_15519 | sta | 0.2 | last meaningful line 0.0 h ago (1723/1723 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68295_tt_15519 | so_68295_tt_15519 | sta | 0.2 | last meaningful line 0.0 h ago (2512/2512 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68344_ff_89586 | so_68344_ff_89586 | sta | 0.2 | last meaningful line -0.0 h ago (11511/11511 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68344_tt_89586 | so_68344_tt_89586 | sta | 0.2 | last meaningful line 0.0 h ago (38450/38450 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68391_ff_43438 | so_68391_ff_43438 | sta | 0.2 | last meaningful line 0.0 h ago (1732/1732 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68391_tt_43438 | so_68391_tt_43438 | sta | 0.2 | last meaningful line -0.0 h ago (34059/34059 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | tt_setup_measure_grt | 4.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 14039.7 last 14039.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5897/5897 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5516/5516 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_1_cts | 1.2 | repair_Viol best 1118 last 1118 rows 701 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | tt_setup_repair | 5.8 | repair_TNS best 3211.43 last 3211.43 rows 264 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | tt_setup_measure | 6.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6093/6093 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7298/7298 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6927/6927 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | tt_setup_repair | 4.1 | repair_TNS best 24096.9 last 24096.9 rows 547 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 24096.9 last 24096.9 rows 519 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | tt_setup_repair | 1.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 4.3 | last meaningful line 0.2 h ago (1307/2249 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 4.0 | repair_TNS best 16135.6 last 16135.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (7295/7295 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 5.8 | last meaningful line 0.3 h ago (170/170 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair | 4.1 | repair_Viol best 471 last 471 rows 19 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.6 | repair_TNS best 1.10432e+06 last 1.10432e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.3 | repair_TNS best 1.07636e+06 last 1.07636e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | tt_setup_repair | 4.2 | repair_TNS best 13165 last 13165 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 5.6 | last meaningful line 0.2 h ago (5704/5704 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | tt_setup_repair_grt | 6.7 | repair_Violations best 209 last 516 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 4_1_cts | 5.5 | last meaningful line 0.1 h ago (7538/7538 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_1_grt | 4.2 | last meaningful line 0.2 h ago (1316/1643 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 63.0 |  | NO-DATA: no log found |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 2.9 | last meaningful line 2.8 h ago (3/3 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | hold_gate | 3.8 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 164 last 197 rows 28 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r889141819-3627308 | kv3_hg_v1__r889141819 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-3682148 | kv3_hg_v1__r8dffc461a | 3_4_place_resized | 1.0 | repair_Remaining best 138220 last 138220 rows 94 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-3885069 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 0.9 | overflow best 0.1344 last 0.1344 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p5-3967372 | kv3_hg_v1p5 | 3_3_place_gp | 0.9 | overflow best 0.1972 last 0.1973 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v4-3516072 | kv3_hgi_v4 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2170643 | kv3_pc | 3_5_place_dp | 1.7 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-2322557 | kv3_pc | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.4035 last 0.4035 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-596167 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.5 h ago (60/60 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_838625_pg_19773 | so_838625_pg_19773 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_838660_pg_32640 | so_838660_pg_32640 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_838680_pg_62 | so_838680_pg_62 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_838753_pg_59633 | so_838753_pg_59633 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_838787_pg_70883 | so_838787_pg_70883 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_838789_pg_10184 | so_838789_pg_10184 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_838952_pg_52944 | so_838952_pg_52944 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_839000_pg_13394 | so_839000_pg_13394 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 10.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 5.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 41.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_1_grt | 10.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 11.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | 5_2_route | 4.5 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 35.0 | drt_violations best 114 last 114 rows 35 | before-window best 7501, window best 114 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.4 | repair_Violations best 2035 last 2035 rows 13 | before-window best 85759, window best 2035 | PROGRESS: repair_Violations improved 97.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 23.8 | drt_violations best 2904 last 2904 rows 24 | before-window best 3371, window best 2904 | PROGRESS: drt_violations improved 13.9 % in window |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 5_2_route | 7.1 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 8.9 | repair_TNS best 0 last 0 rows 522 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 34.2 | last meaningful line 1.2 h ago (302/303 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_1_grt | 6.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1126671 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 54.1 | drt_violations best 4 last 4 rows 52 | before-window best 540, window best 4 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 11.8 | drt_violations best 1718 last 1718 rows 15 | before-window best 9219, window best 1718 | PROGRESS: drt_violations improved 81.4 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 11.2 | drt_violations best 98737 last 98737 rows 4 | before-window best 261083, window best 98737 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 6.9 | last meaningful line 0.2 h ago (12393/12393 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 6.8 | last meaningful line 0.3 h ago (5979/5979 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 37.9 | drt_violations best 169032 last 169032 rows 5 | before-window best 256151, window best 169032 | PROGRESS: drt_violations improved 34.0 % in window |  |

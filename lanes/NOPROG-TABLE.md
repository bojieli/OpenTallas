# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 17:16 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 15, 'UNSIGNABLE': 2, 'GRT-STUCK': 1, 'GRT-LABEL': 11, 'YOUNG': 248, 'NO-DATA': 39, 'KEEP': 9, 'EXCLUDED': 1, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 11.1 | last meaningful line 7.8 h ago (284/1320 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair_grt | 14.1 | repair_Remaining best 441660 last 441660 rows 37 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -728.80 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 55.3 | grt rounds 11 overflow 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 -> 55:2611 | UNSIGNABLE: GRT overflow flat: overflow 2367 at iteration 50 -> 2611 at iteration 55: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 34.9 | drt_violations best 3 last 3 rows 55 | before-window best 3, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (K6-KVOTHER decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 45.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 58.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 55.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-4045646 | col_h10_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 100729 last 100729 rows 1 | before-window best 100729, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 26.1 | drt_violations best 6520 last 6729 rows 22 | before-window best 6520, window best 6729 | NO-PROGRESS: drt_violations best 6729 vs 6520 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-ROWS-R2-LEAF decide |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 45.2 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-226224 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 72250.3 last 72250.3 rows 1 | before-window best 72250.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2915815 | col_h9_r1__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 48.7 | drt_violations best 4307 last 7209 rows 20 | before-window best 4307, window best 7209 | NO-PROGRESS: drt_violations best 7209 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 48.7 | last meaningful line 22.2 h ago (288/1365 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 48.7 | last meaningful line 41.1 h ago (281/1367 lines) | NO-PROGRESS: no new non-iteration log line for 41.1 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 48.6 | last meaningful line 40.3 h ago (282/1354 lines) | NO-PROGRESS: no new non-iteration log line for 40.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 51.7 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 51.6 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3563458 | col_h9_r0_p3__t1 | 5_1_grt | 8.8 | grt rounds 5 overflow 5:109967 -> 10:2144 -> 15:1817 -> 20:1793 -> 25:2232 | GRT-LABEL: DESIGN-FAIL: overflow 2144 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 26.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 14.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 16.9 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: overflow 60412 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 10.4 | grt rounds 3 overflow 5:106268 -> 10:3579 -> 15:2526 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 5.6 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_1_grt | 7.5 | grt rounds 2 overflow 5:1908 -> 10:1383 | GRT-LABEL: DESIGN-FAIL: overflow 1383 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 7.3 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-2541082 | cbn_q01 | 3_3_place_gp | 0.8 | overflow best 0.3118 last 0.3118 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_2_route | 8.0 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl911743eb-3043495 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 40559.7 last 40559.7 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.469 last 0.469 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2136926 | col_h10_r2__t1 | 5_2_route | 10.4 | drt_violations best 831 last 980 rows 34 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | hold_after_tt | 5.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 18433.3 last 18433.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 88146.8 last 88146.8 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 13560.8 last 13560.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 43211.5 last 43211.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 61.7 | repair_TNS best 12435 last 12435 rows 96 | YOUNG: evidence 2.5 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 21133.2 last 21133.2 rows 167 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 34796 last 34796 rows 37 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (3488/3503 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 1378 last 1378 rows 5 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2900722 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 12472 last 12472 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | abstract_exact | 19.0 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3917/3917 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | postcts_gate_FF | 8.6 | last meaningful line 0.0 h ago (550/550 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3584/3585 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6162/6162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-1210442 | kv3_hub_Eo | 3_4_place_resized | 1.7 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12-3121299 | kv3_pv_v12 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 5_1_grt | 13.7 | last meaningful line 0.7 h ago (278/1286 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3137629 | kv3_pv_v4e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1954834 | kv3_pv_v4ne | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-1932662 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.2 | overflow best 0.3028 last 0.422 rows 237 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (5964/5964 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 4.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t26-1436585 | slice_station__t26 | abstract_exact | 5.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (5778/5778 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (1946/1952 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_3214327_ff_69077 | so_3214327_ff_69077 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_3214327_tt_69077 | so_3214327_tt_69077 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | postcts_gate_FF | 6.6 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-243125 | col_h10_r2__t1 | 5_2_route | 10.4 | drt_violations best 4494 last 4494 rows 25 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6722/6722 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 9.7 | last meaningful line 1.5 h ago (1288/2304 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (1288/1290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | tt_setup_repair | 2.8 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 1191.44 last 1191.44 rows 305 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/91 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (1312/1373 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-1842501 | hd_lep0N_w | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (268/1310 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | tt_setup_repair | 4.2 | repair_TNS best 13.129 last 13.129 rows 366 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 12.1 | last meaningful line 0.5 h ago (312/313 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2781684 | serdes__t4 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (293/1301 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (5884/5884 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 5.2 | drt_violations best 70384 last 70384 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | 5_2_route | 7.2 | drt_violations best 70790 last 70790 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | 6_report | 7.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | eco2-base-672733 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-1982091 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 22061 last 22061 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 154 last 179 rows 34 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 9.1 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 168 last 200 rows 30 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 168 last 190 rows 37 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-870657 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 14194 last 14194 rows 3 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3950620 | hd_serdes | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1055987 | kv3_pv_v2n | pregrt_ff_hold | 9.4 | repair_TNS best 171128 last 171128 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 9.1 | drt_violations best 2 last 2 rows 46 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc2 | ot-fslew-rerun-2146119 | ot-fslew-rerun | 4_1_cts | 1.9 | repair_Violations best 39 last 39 rows 121 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | otc-3246283-20670 | 3246283 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3248214-16477 | 3248214 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3334647-24971 | 3334647 | openroad | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3339071-29040 | 3339071 | openroad | 0.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3453120-21068 | 3453120 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3454127-2961 | 3454127 | openroad | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3455059-1737 | 3455059 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3457363-15207 | 3457363 | openroad | 0.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3534410-28415 | 3534410 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3560389-500 | 3560389 | openroad | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3562624-25508 | 3562624 | openroad | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3834572-9316 | 3834572 | openroad | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3855292-30481 | 3855292 | openroad | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3909030-30094 | 3909030 | openroad | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-4026512-2453 | 4026512 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-4026845-14110 | 4026845 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-4027773-21641 | 4027773 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-206962-6948 | 206962 | e16cb92c1a91 | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-212226-1405 | 212226 | e16cb92c1a91 | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-235367-7576 | 235367 | e16cb92c1a91 | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-263595-11633 | 263595 | e16cb92c1a91 | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-635746-19559 | 635746 | e16cb92c1a91 | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-655292-7391 | 655292 | e16cb92c1a91 | 0.2 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-721417-13728 | 721417 | e16cb92c1a91 | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-78527-32320 | 78527 | e16cb92c1a91 | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-945156-9199 | 945156 | c303603e63ad | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-965735-10291 | 965735 | c303603e63ad | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_187380_ff_88814 | so_187380_ff_88814 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_187482_pg_47444 | so_187482_pg_47444 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_187919_pg_14434 | so_187919_pg_14434 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_188453_ff_72067 | so_188453_ff_72067 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188453_tt_72067 | so_188453_tt_72067 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188460_pg_17444 | so_188460_pg_17444 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_188464_ff_46532 | so_188464_ff_46532 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188464_tt_46532 | so_188464_tt_46532 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188515_pg_25365 | so_188515_pg_25365 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_188516_ff_13192 | so_188516_ff_13192 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188516_tt_13192 | so_188516_tt_13192 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188564_pg_28439 | so_188564_pg_28439 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_188618_ff_53868 | so_188618_ff_53868 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188618_tt_53868 | so_188618_tt_53868 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_188658_pg_1016 | so_188658_pg_1016 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_189113_pg_11946 | so_189113_pg_11946 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_189630_tt_4385 | so_189630_tt_4385 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_189658_ff_67852 | so_189658_ff_67852 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_189658_tt_67852 | so_189658_tt_67852 | tt_setup_repair_fallback | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_28331_pg_33284 | so_28331_pg_33284 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_28464_pg_90479 | so_28464_pg_90479 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_28607_pg_46961 | so_28607_pg_46961 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_28642_pg_46062 | so_28642_pg_46062 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_28758_tt_19748 | so_28758_tt_19748 | tt_setup_repair_fallback | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_28778_ff_73516 | so_28778_ff_73516 | tt_setup_repair_fallback | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_28778_tt_73516 | so_28778_tt_73516 | tt_setup_repair_fallback | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_28785_tt_91595 | so_28785_tt_91595 | tt_setup_repair_fallback | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_28950_pg_53899 | so_28950_pg_53899 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_358161_ff_6369 | so_358161_ff_6369 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358161_tt_6369 | so_358161_tt_6369 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358198_pg_78457 | so_358198_pg_78457 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_358249_ff_23677 | so_358249_ff_23677 | reg_fanout | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358249_tt_23677 | so_358249_tt_23677 | reg_fanout | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358324_tt_19251 | so_358324_tt_19251 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358356_ff_35444 | so_358356_ff_35444 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358382_tt_29770 | so_358382_tt_29770 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358393_pg_18854 | so_358393_pg_18854 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_358451_ff_70839 | so_358451_ff_70839 | reg_fanout | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358451_tt_70839 | so_358451_tt_70839 | reg_fanout | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358459_ff_45643 | so_358459_ff_45643 | clk_freeze_check | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358459_tt_45643 | so_358459_tt_45643 | clk_freeze_check | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358463_ff_95659 | so_358463_ff_95659 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358463_tt_95659 | so_358463_tt_95659 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358699_pg_17331 | so_358699_pg_17331 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_358783_ff_79185 | so_358783_ff_79185 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_358783_tt_79185 | so_358783_tt_79185 | tt_setup_repair_fallback | 0.3 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_551632_ff_19753 | so_551632_ff_19753 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_551632_tt_19753 | so_551632_tt_19753 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_551718_ff_90907 | so_551718_ff_90907 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_551718_tt_90907 | so_551718_tt_90907 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_551723_ff_64960 | so_551723_ff_64960 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_551723_tt_64960 | so_551723_tt_64960 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_552641_ff_3153 | so_552641_ff_3153 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_552641_tt_3153 | so_552641_tt_3153 | tt_setup_repair_fallback | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_893672_ff_10105 | so_893672_ff_10105 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_893672_tt_10105 | so_893672_tt_10105 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_893793_ff_10688 | so_893793_ff_10688 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_893793_tt_10688 | so_893793_tt_10688 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894135_ff_92634 | so_894135_ff_92634 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894135_tt_92634 | so_894135_tt_92634 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894143_ff_64528 | so_894143_ff_64528 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894143_tt_64528 | so_894143_tt_64528 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894187_ff_67683 | so_894187_ff_67683 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894187_tt_67683 | so_894187_tt_67683 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894196_ff_91283 | so_894196_ff_91283 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894196_tt_91283 | so_894196_tt_91283 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894199_ff_69414 | so_894199_ff_69414 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894199_tt_69414 | so_894199_tt_69414 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894206_ff_4283 | so_894206_ff_4283 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894206_tt_4283 | so_894206_tt_4283 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894215_ff_80334 | so_894215_ff_80334 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894215_tt_80334 | so_894215_tt_80334 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894216_ff_84187 | so_894216_ff_84187 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894216_tt_84187 | so_894216_tt_84187 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894218_ff_31185 | so_894218_ff_31185 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894218_tt_31185 | so_894218_tt_31185 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894243_ff_67864 | so_894243_ff_67864 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894243_tt_67864 | so_894243_tt_67864 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894315_ff_98559 | so_894315_ff_98559 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894315_tt_98559 | so_894315_tt_98559 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894361_ff_60816 | so_894361_ff_60816 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894361_tt_60816 | so_894361_tt_60816 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894368_ff_77999 | so_894368_ff_77999 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894368_tt_77999 | so_894368_tt_77999 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894447_ff_54117 | so_894447_ff_54117 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894447_tt_54117 | so_894447_tt_54117 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894471_ff_70665 | so_894471_ff_70665 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894471_tt_70665 | so_894471_tt_70665 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894472_ff_4060 | so_894472_ff_4060 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894472_tt_4060 | so_894472_tt_4060 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_894608_ff_87909 | so_894608_ff_87909 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894608_tt_87909 | so_894608_tt_87909 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894630_ff_26342 | so_894630_ff_26342 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894630_tt_26342 | so_894630_tt_26342 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894741_ff_87085 | so_894741_ff_87085 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_894741_tt_87085 | so_894741_tt_87085 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_895037_ff_40705 | so_895037_ff_40705 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_895037_tt_40705 | so_895037_tt_40705 | tt_setup_repair_fallback | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_895366_ff_93456 | so_895366_ff_93456 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_895366_tt_93456 | so_895366_tt_93456 | clk_freeze_check | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (275/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 67335.7 last 67335.7 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 83766.2 last 83766.2 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 103297 last 103297 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 108141 last 108141 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_1_grt | 5.1 | repair_Remaining best 106063 last 106063 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 104496 last 104496 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | postcts_gate_TT | 6.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 102280 last 102280 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | 5_2_route | 12.7 | drt_violations best 240 last 240 rows 14 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (8354/8354 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | hat_gate_before_TT | 12.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.4 | overflow best 0.2996 last 0.5046 rows 618 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (2042/2063 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | tt_setup_repair | 6.5 | repair_TNS best 30701.8 last 30701.8 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | postcts_gate_FF | 6.7 | last meaningful line 0.1 h ago (42772/42772 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_1_grt | 6.6 | last meaningful line 0.3 h ago (1320/1931 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | tt_setup_repair | 7.2 | repair_TNS best 1.01031e+06 last 1.01031e+06 rows 334 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | s81cv2_old_TT_4035706_1796346851 | s81cv2_old_TT_4035706_1796346851 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 37889.6 last 37889.6 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 134020 last 134020 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 13639.5 last 13639.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.2 h ago (1280/2291 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 325 last 325 rows 9 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | postcts_gate_TT | 7.1 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v3-3353616 | kv3_hgi_v3 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 18.4 | last meaningful line 0.5 h ago (285/286 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 2_1_floorplan | 0.8 | last meaningful line 0.3 h ago (1414/1414 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_4_place_resized | 1.9 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (283/1287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7134/7134 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3179909 | serdes__t3 | 3_3_place_gp | 1.2 | overflow best 0.8588 last 0.8588 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 7.0 | drt_violations best 109865 last 109865 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3473650 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.1 | last meaningful line 1.5 h ago (84/84 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 1.7 | overflow best 0.6397 last 0.6397 rows 27 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3439366 | svc_lo_dsdv_svc_rs__t2 | 2_1_floorplan | 1.1 | repair_Viol best 4022 last 4022 rows 1070 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | otc-1021404-14504 | 1021404 | route | 0.2 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_68210_pg_71607 | so_68210_pg_71607 | otrun_resign | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_68295_pg_15519 | so_68295_pg_15519 | otrun_resign | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_68344_pg_89586 | so_68344_pg_89586 | otrun_resign | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_68391_pg_43438 | so_68391_pg_43438 | otrun_resign | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_728097_pg_71629 | so_728097_pg_71629 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (272/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551_h-2135713 | cbx_q10 | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 9.6 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 14039.7 last 14039.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7001/7001 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6793/6793 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6811/6811 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | hold_gate | 6.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.1 h ago (72/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (7853/7853 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7279/7279 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | tt_setup_repair | 4.6 | repair_TNS best 5631.45 last 5631.45 rows 100 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 10317.2 last 10317.2 rows 60 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 14382.5 last 14382.5 rows 216 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-3143093 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 4.5 | repair_TNS best 14238.5 last 14238.5 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (7845/7845 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 6.3 | last meaningful line 0.3 h ago (281/283 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | pregrt_ff_hold | 4.6 | repair_TNS best 28677 last 28677 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 9.1 | repair_TNS best 1.10432e+06 last 1.10432e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 8.8 | repair_TNS best 1.07636e+06 last 1.07636e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | pregrt_ff_hold | 4.7 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (5730/5730 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | hat_gate_before_FF | 7.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | pregrt_ff_hold | 6.0 | repair_TNS best 970.426 last 970.426 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | postcts_gate_FF | 4.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 63.5 |  | NO-DATA: no log found |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 3.4 | last meaningful line 3.3 h ago (3/3 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | s81cv2_new_FF_806344_1796346841 | s81cv2_new_FF_806344_1796346841 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 242536 last 242536 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 164 last 191 rows 37 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-3967372 | kv3_hg_v1p5 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.2024 last 0.2024 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-596167 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 1.0 h ago (60/60 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_838625_pg_19773 | so_838625_pg_19773 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_838660_pg_32640 | so_838660_pg_32640 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_838680_pg_62 | so_838680_pg_62 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_838753_pg_59633 | so_838753_pg_59633 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_838787_pg_70883 | so_838787_pg_70883 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_838789_pg_10184 | so_838789_pg_10184 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_838952_pg_52944 | so_838952_pg_52944 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_839000_pg_13394 | so_839000_pg_13394 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 10.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 6.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 41.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_1_grt | 11.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | s81cv2_old_FF_1225353_1796346852 | s81cv2_old_FF_1225353_1796346852 | 5_1_grt | 0.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 5_2_route | 11.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 11.0 | drt_violations best 169172 last 169172 rows 1 | before-window best 169172, window best 169172 | PROGRESS: drt_violations: active iteration at 39442 < best completed total 169172 (in-iter |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 35.5 | drt_violations best 111 last 111 rows 37 | before-window best 5910, window best 111 | PROGRESS: drt_violations improved 98.1 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 6.9 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 9.0 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 9.4 | repair_TNS best 0 last 0 rows 654 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_2_route | 34.7 | last meaningful line 1.7 h ago (302/303 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_1_grt | 6.6 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | s81cv2_new_FF_3937996_1796346894 | s81cv2_new_FF_3937996_1796346894 | 5_1_grt | 0.0 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 54.6 | drt_violations best 4 last 4 rows 52 | before-window best 343, window best 4 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 12.3 | drt_violations best 1718 last 1718 rows 15 | before-window best 9058, window best 1718 | PROGRESS: drt_violations improved 81.0 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_1_grt | 5.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 11.7 | drt_violations best 98737 last 98737 rows 4 | before-window best 261083, window best 98737 | PROGRESS: drt_violations improved 62.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 4.7 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 4_1_cts | 7.4 | last meaningful line 0.2 h ago (12754/12754 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 4_1_cts | 7.3 | last meaningful line 0.3 h ago (6127/6127 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 38.4 | drt_violations best 169032 last 169032 rows 5 | before-window best 256151, window best 169032 | PROGRESS: drt_violations improved 34.0 % in window |  |

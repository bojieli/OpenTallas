# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'NO-PROGRESS': 9, 'GRT-LABEL': 15, 'YOUNG': 228, 'NO-DATA': 23, 'KEEP': 7, 'EXCLUDED': 2, 'PROGRESS': 31}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 20.9 | grt rounds 2 overflow 5:81884 -> 10:60412 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -388.91 ps (< -300, gate TT >= -42); job age 20 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 62.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 59.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 58.6 | drt_violations best 4 last 4 rows 56 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 49.2 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 52.7 | drt_violations best 4307 last 7121 rows 21 | before-window best 4307, window best 7121 | NO-PROGRESS: drt_violations best 7121 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 52.7 | last meaningful line 25.4 h ago (288/1370 lines) | NO-PROGRESS: no new non-iteration log line for 25.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 52.7 | last meaningful line 44.2 h ago (281/1368 lines) | NO-PROGRESS: no new non-iteration log line for 44.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 52.6 | last meaningful line 43.5 h ago (282/1357 lines) | NO-PROGRESS: no new non-iteration log line for 43.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 55.7 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 55.6 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 8.6 | grt rounds 3 overflow 5:109429 -> 10:7828 -> 15:6220 | GRT-LABEL: DESIGN-FAIL: overflow 7828 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 3.4 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 30.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 18.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 14.4 | grt rounds 5 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 9.6 | grt rounds 2 overflow 5:45412 -> 10:43096 | GRT-LABEL: DESIGN-FAIL: overflow 43096 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 9.3 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 11.3 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 10.3 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7706/7706 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 8.2 | last meaningful line 2.5 h ago (1287/2312 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_2_route | 9.3 | drt_violations best 23378 last 23378 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 69337.6 last 69337.6 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 8.1 | last meaningful line 0.2 h ago (1179/1179 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 5_1_grt | 8.0 | last meaningful line 0.1 h ago (1176/1176 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3665433 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.5 | overflow best 0.4198 last 0.4198 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1287/2294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 182970 last 182970 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_Violations best 6543 last 6557 rows 109 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 8.8 | drt_violations best 19442 last 19442 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 4.2 | last meaningful line 1.5 h ago (304/1314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | tt_setup_repair | 3.3 | repair_TNS best 18162.4 last 18162.4 rows 44 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (9423/9423 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | pregrt_ff_hold | 4.2 | repair_TNS best 4346.84 last 4346.84 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (155/155 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 8.3 | drt_violations best 6193 last 6193 rows 9 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (263/1270 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 12.2 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | drt0255-ctrl-s81_st48_ot6on-3723834 | drt0255-ctrl-s81_st48_ot6on | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | drt0255-ctrl-s81_st48_ot6unset-3723388 | drt0255-ctrl-s81_st48_ot6unset | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1920172 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.9 | overflow best 0.2226 last 0.2226 rows 43 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 269986 last 269986 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 13.7 | repair_Violations best 461 last 648 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 10.9 | last meaningful line 1.5 h ago (1289/2313 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | postcts_gate_TT | 9.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_bftile__t1-3972144 | ot_s81_bftile__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2330162 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.6 | overflow best 0.2987 last 0.4092 rows 154 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (2169/2195 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2584143 | serdes__t1 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (109/109 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 10.9 | last meaningful line 0.1 h ago (1970/2006 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 6.3 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 9.2 | drt_violations best 6 last 6 rows 42 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-3236015 | slice_station__t26 | 3_3_place_gp | 0.9 | overflow best 0.1999 last 0.1999 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-3436971 | slw_st_a_v1 | 3_3_place_gp | 0.7 | overflow best 0.4472 last 0.4623 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | abstract_exact | 11.2 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2615644-22119 | 2615644 | openroad | 1.3 | last meaningful line 1.3 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2616855-6218 | 2616855 | openroad | 1.3 | last meaningful line 1.3 h ago (129/129 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2617170-18943 | 2617170 | openroad | 1.3 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2618046-13583 | 2618046 | openroad | 1.3 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2896079-22995 | 2896079 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2900015-11113 | 2900015 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2958094-460 | 2958094 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2996426-7627 | 2996426 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3005040-13200 | 3005040 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3034135-18589 | 3034135 | 112bac378925 | 1.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3128754-5132 | 3128754 | 112bac378925 | 1.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3169491-31730 | 3169491 | 112bac378925 | 1.0 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3234714-2556 | 3234714 | pgc2 | 0.9 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3733517-29677 | 3733517 | parent | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3733586-29539 | 3733586 | parent | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3775568-29582 | 3775568 | parent | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3856865-29565 | 3856865 | fc0e0d70a653 | 0.3 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3978724-17811 | 3978724 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 1.0 h ago (72/79 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 66587.6 last 66587.6 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | postcts_gate_FF | 13.0 | last meaningful line 0.0 h ago (831/831 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 56262.7 last 56262.7 rows 357 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 13.0 | drt_violations best 56647 last 56647 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 55657.5 last 55657.5 rows 362 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 28647.8 last 28647.8 rows 376 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 58686.1 last 58686.1 rows 436 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (1330/1841 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 5_1_grt | 3.1 | last meaningful line 0.3 h ago (314/316 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.5 h ago (67/67 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 13.4 | repair_TNS best 70110.3 last 70110.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (8884/8885 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dtrial-psm-3226993 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-3317152 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-3361304 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 2.7 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | hfd-tie-pdn-fixed | hfd-tie-pdn-fixed | fixed.gen | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-1167588-5080 | 1167588 | 5d1af4309497 | 0.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-1211476-9495 | 1211476 | 5d1af4309497 | 0.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-162889-8943 | 162889 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-2117393-19794 | 2117393 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2118359-30323 | 2118359 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2119240-24409 | 2119240 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2120536-23316 | 2120536 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2123068-3275 | 2123068 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2124169-10978 | 2124169 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2124499-18028 | 2124499 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2126760-24958 | 2126760 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2129994-24195 | 2129994 | 5d1af4309497 | 0.5 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-2344355-22978 | 2344355 | 5d1af4309497 | 0.4 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3265886-9928 | 3265886 | 5d1af4309497 | 0.2 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3781605-9025 | 3781605 | 5d1af4309497 | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3996327-20644 | 3996327 | macros_only_3 | 1.3 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-47412-16173 | 47412 | 5d1af4309497 | 0.0 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-870819-31481 | 870819 | 5d1af4309497 | 1.0 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-955398-23419 | 955398 | 5d1af4309497 | 0.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-975613-29413 | 975613 | 5d1af4309497 | 0.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_plan | tiles_tiles_r23_T_plan | plan | 1.3 | last meaningful line 1.2 h ago (10/10 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-3272555 | cbx_q10 | 3_3_place_gp | 0.2 | overflow best 0.3174 last 0.3207 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | tt_setup_repair | 0.4 | repair_TNS best 0.104 last 0.104 rows 3 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | tt_setup_repair | 2.6 | repair_TNS best 5577.44 last 5577.44 rows 360 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | tt_setup_repair | 2.5 | repair_TNS best 97844.6 last 97844.6 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 2175.29 last 2175.29 rows 216 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 31112.4 last 31112.4 rows 35 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 129708 last 129708 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 101259 last 101259 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 158500 last 158500 rows 58 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 154983 last 154983 rows 66 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 3296.86 last 3296.86 rows 211 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 169372 last 169372 rows 74 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 103382 last 103382 rows 86 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-coll_core-2551510 | coll_core | 3_3_place_gp | 0.7 | overflow best 0.0483 last 0.0483 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-gunit__t1-3454279 | gunit__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_host_e-327975 | hd_host_e | postcts_gate_TT | 2.3 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_host_w-3293098 | hd_host_w | 3_3_place_gp | 0.2 | overflow best 0.6506 last 0.6506 rows 23 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-hd_mesh_e-3497442 | hd_mesh_e | 5_2_route | 0.1 | last meaningful line 0.0 h ago (217/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-3302494 | hd_spn | 3_3_place_gp | 0.2 | overflow best 0.2049 last 0.2049 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_tile-3199573 | hd_tile | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | pregrt_ff_hold | 2.6 | repair_Violations best 10558 last 10558 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1254227 | kv3_pv_v7e | 3_3_place_gp | 1.6 | overflow best 0.0996 last 0.0996 rows 45 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | tt_setup_repair | 2.6 | repair_Violations best 539 last 772 rows 22 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | postcts_gate_TT | 1.1 | last meaningful line 0.0 h ago (2842/2842 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 4_1_cts | 3.0 | repair_Viol best 1257 last 1257 rows 613 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5803/5803 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.4 | overflow best 0.2983 last 0.4691 rows 559 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 49.1 |  | NO-DATA: no log found |  |
| epyc7 | eco-abs-3546070 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | eco2-base-3534650 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3533389-14363 | 3533389 | iter0 | 0.1 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 11.4 | repair_TNS best 83766.2 last 83766.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4033116 | col_h10_r0_p1__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.8 h ago (70/82 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 47534.5 last 47534.5 rows 56 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 48747.5 last 48747.5 rows 53 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 10.6 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (6753/6753 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | tt_setup_repair | 2.4 | repair_TNS best 29153.4 last 29153.4 rows 76 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 27795.1 last 27795.1 rows 438 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 110208 last 110208 rows 88 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 180216 last 180216 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | tt_setup_repair | 2.4 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 80938.9 last 80938.9 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 32094.1 last 32094.1 rows 400 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (1277/1278 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | tt_setup_repair | 2.1 | repair_TNS best 27248.2 last 27248.2 rows 480 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | tt_setup_repair | 2.5 | repair_TNS best 5532.5 last 5532.5 rows 204 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 8901.23 last 8901.23 rows 115 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 10.8 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 44014.7 last 44014.7 rows 616 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 44304.2 last 44304.2 rows 543 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6993/6993 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (7829/7829 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9122/9122 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (7606/7606 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (8134/8134 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | pregrt_ff_hold | 4.7 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.4 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (6657/6657 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6293/6293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3900937 | kv3_pc | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 3_3_place_gp | 2.7 | overflow best 0.236 last 0.236 rows 36 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 3_3_place_gp | 2.8 | overflow best 0.2107 last 0.2107 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_3_place_gp | 3.2 | overflow best 0.1922 last 0.1922 rows 41 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (5083/5083 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | postcts_gate_TT | 11.4 | last meaningful line -0.0 h ago (31159/31159 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-2467380 | ot_s81sl_kv_leaf__t5 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t59-1190975 | ot_s81sl_leaf__t59 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | tt_setup_repair | 2.2 | repair_TNS best 24670.2 last 24670.2 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | tt_setup_repair | 2.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | postcts_gate_TT | 10.8 | last meaningful line 0.1 h ago (797/797 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_1_grt | 10.5 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 10.7 | drt_violations best 89605 last 89605 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | hat_gate_before_TT | 3.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | postcts_gate_FF | 10.6 | last meaningful line -0.0 h ago (46571/46571 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (5851/5851 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 11.2 | repair_TNS best 2.04629e+06 last 2.04629e+06 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (83/83 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_1_grt | 6.8 | repair_Remaining best 32320 last 32320 rows 174 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.2 h ago (2317/3359 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 9.4 | last meaningful line 1.0 h ago (1288/2297 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 51221.6 last 51221.6 rows 608 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 5492.67 last 5492.67 rows 244 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (1279/2293 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 101839 last 101839 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (7600/7600 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 22.4 | drt_violations best 63412 last 63412 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_4_place_resized | 4.8 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3762192 | kv3_pc | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-318528 | kv3_pv_v3 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7322/7322 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-794871 | kv3_pv_v6n | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 6.9 | last meaningful line 0.2 h ago (1939/1982 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-632231 | serdes__t14 | 3_3_place_gp | 1.8 | overflow best 0.1982 last 0.3401 rows 113 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2204492 | serdes__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 11.0 | drt_violations best 10053 last 10053 rows 7 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.7 | last meaningful line 2.0 h ago (87/87 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2206285-8264 | 2206285 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2224572-18168 | 2224572 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-2792101-17135 | 2792101 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1984824_pg_73676 | so_1984824_pg_73676 | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 13.6 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | tt_setup_repair | 5.6 | repair_TNS best 108550 last 108550 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | tt_setup_repair | 5.7 | repair_TNS best 144956 last 144956 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | tt_setup_repair | 5.7 | repair_TNS best 4045.42 last 4045.42 rows 244 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 16715.1 last 16715.1 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 8.7 | repair_TNS best 100528 last 100528 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 78016.4 last 78016.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | tt_setup_repair | 5.7 | repair_TNS best 11111.8 last 11111.8 rows 361 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 28160 last 28160 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 8.4 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 12671.1 last 12671.1 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 8.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 8.5 | last meaningful line 0.1 h ago (2819/2850 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | pregrt_ff_hold | 8.8 | repair_TNS best 50453.4 last 50453.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 8.6 | last meaningful line 0.7 h ago (283/1290 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 11.3 | repair_Remaining best 384099 last 384099 rows 60 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | tt_setup_repair_grt | 10.1 | last meaningful line 0.0 h ago (619/619 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | postcts_gate_TT | 11.2 | last meaningful line 0.2 h ago (2198/2198 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | hat_gate_after_FF | 10.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 8.7 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 67.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 2.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 3.4 |  | NO-DATA: no log found |  |
| intel1 | otc-3115888-13854 | 3115888 | 5b326fa32668 | 0.3 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | so_3187959_pg_6835 | so_3187959_pg_6835 | pg_check | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 51781.6 last 51781.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 14.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_2_route | 8.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_2_route | 8.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 10.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 45.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | tt_setup_repair | 0.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 10.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 16.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 15.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 15.1 | repair_Remaining best 310969 last 310969 rows 220 | before-window best 529969, window best 310969 | PROGRESS: repair_Remaining improved 41.3 % in window |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 15.0 | drt_violations best 1 last 1 rows 40 | before-window best 169172, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 39.5 | drt_violations best 85 last 89 rows 42 | before-window best 277, window best 85 | PROGRESS: drt_violations improved 69.3 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 16.1 | drt_violations best 45647 last 45647 rows 2 | before-window best 221526, window best 45647 | PROGRESS: drt_violations improved 79.4 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 13.1 | drt_violations best 2 last 2 rows 53 | before-window best 1432, window best 2 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 3_5_place_dp | 2.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 11.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 1201 last 1201 rows 12 | before-window best 108141, window best 1201 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.4 | overflow best 0.1976 last 0.1976 rows 1403 | before-window best 0.3025, window best 0.1976 | PROGRESS: overflow improved 34.7 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 16.3 | drt_violations best 1038 last 5547 rows 18 | before-window best 2810, window best 1038 | PROGRESS: drt_violations improved 63.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 30.1 | drt_violations best 6280 last 6280 rows 23 | before-window best 6520, window best 6280 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 15.7 | drt_violations best 90049 last 90049 rows 7 | before-window best 127485, window best 90049 | PROGRESS: drt_violations improved 29.4 % in window |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 11.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 11.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 11.4 | repair_TNS best 0 last 0 rows 810 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 42.4 | drt_violations best 157705 last 157705 rows 7 | before-window best 169032, window best 157705 | PROGRESS: drt_violations improved 6.7 % in window |  |

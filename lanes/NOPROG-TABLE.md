# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 22:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-STUCK': 1, 'NO-PROGRESS': 9, 'UNSIGNABLE': 2, 'GRT-LABEL': 16, 'YOUNG': 219, 'NO-DATA': 34, 'KEEP': 7, 'EXCLUDED': 2, 'PROGRESS': 32}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 64.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 60.3 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | tt_setup_repair | 4.6 | repair_TNS best 218757 last 218757 rows 34 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -301.95 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | tt_setup_repair | 4.6 | repair_TNS best 57050.3 last 57050.3 rows 134 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -411.24 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 59.9 | drt_violations best 4 last 4 rows 56 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 50.4 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 53.9 | drt_violations best 4307 last 6818 rows 22 | before-window best 4307, window best 6818 | NO-PROGRESS: drt_violations best 6818 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 53.9 | last meaningful line 26.4 h ago (288/1371 lines) | NO-PROGRESS: no new non-iteration log line for 26.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 53.9 | last meaningful line 45.2 h ago (281/1369 lines) | NO-PROGRESS: no new non-iteration log line for 45.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 53.9 | last meaningful line 44.5 h ago (282/1357 lines) | NO-PROGRESS: no new non-iteration log line for 44.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 57.0 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 56.8 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 5_1_grt | 9.2 | grt rounds 3 overflow 5:110121 -> 10:2199 -> 15:1863 | GRT-LABEL: DESIGN-FAIL: overflow 2199 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 9.9 | grt rounds 3 overflow 5:109429 -> 10:7828 -> 15:6220 | GRT-LABEL: DESIGN-FAIL: overflow 7828 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 5.5 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 4.7 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_1_grt | 4.6 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 31.5 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.6 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 19.4 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 15.7 | grt rounds 5 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 10.9 | grt rounds 2 overflow 5:45412 -> 10:43096 | GRT-LABEL: DESIGN-FAIL: overflow 43096 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 10.5 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 11.5 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 9.8 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 9.4 | last meaningful line 3.7 h ago (1287/2320 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 132111 last 132111 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 69337.6 last 69337.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 9.4 | last meaningful line 1.0 h ago (1290/2306 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | tt_setup_repair | 2.5 | repair_TNS best 9131.12 last 9131.12 rows 247 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 7.9 | last meaningful line 1.5 h ago (1287/2325 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 182970 last 182970 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24096.9 last 24096.9 rows 493 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 26605.1 last 26605.1 rows 472 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_1_grt | 7.0 | last meaningful line 0.5 h ago (1281/2303 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_1_grt | 8.1 | repair_TNS best 688.623 last 688.623 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 58744 last 58744 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 3025.38 last 3025.38 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | generate_abstract | 10.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | postcts_gate_FF | 5.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | tt_setup_repair | 4.6 | repair_TNS best 4252.63 last 4252.63 rows 473 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | tt_setup_repair | 5.2 | repair_TNS best 4967.77 last 4967.77 rows 79 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_bftile__t1-1256000 | ot_s81_bftile__t1 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | generate_abstract | 16.3 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (1891/1895 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 9.5 | drt_violations best 3477 last 3477 rows 13 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (2012/2023 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 13.5 | drt_violations best 65381 last 65381 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 0.6 | last meaningful line 0.1 h ago (1250/1250 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 269986 last 269986 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 15.0 | last meaningful line 0.0 h ago (1292/1293 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 12.1 | last meaningful line 0.3 h ago (2693/2718 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 8.1 | last meaningful line 0.5 h ago (1289/2298 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 8.1 | last meaningful line 0.2 h ago (1290/2296 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (1282/2299 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 9.4 | last meaningful line 0.3 h ago (284/1289 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2330162 | ot_s81sl_leaf__t36 | 3_4_place_resized | 2.8 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2584143 | serdes__t1 | 3_3_place_gp | 2.6 | overflow best 0.2476 last 0.2476 rows 72 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | postcts_gate_TT | 12.1 | last meaningful line 0.1 h ago (887/887 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 7.6 | last meaningful line 0.5 h ago (297/960 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_c-881272 | sle_su_c | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8411 last 0.8411 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2408/2408 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6836/6836 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-864639 | slw_su_c | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-864155 | slw_su_c | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-131298-24256 | 131298 | fc0e0d70a653 | 1.1 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3128754-5132 | 3128754 | b2cf3c7c8019 | 2.3 | last meaningful line 0.1 h ago (267/267 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3733517-29677 | 3733517 | macros_only_0 | 1.7 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3733586-29539 | 3733586 | deck_pin | 1.7 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3775568-29582 | 3775568 | deck_pin | 1.6 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3978724-17811 | 3978724 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-817811-18475 | 817811 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_109737_pg_14852 | so_109737_pg_14852 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_4158823_pg_95010 | so_4158823_pg_95010 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_4164850_ff_89428 | so_4164850_ff_89428 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | so_4164850_tt_89428 | so_4164850_tt_89428 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | so_88055_ff_38925 | so_88055_ff_38925 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | so_88055_tt_38925 | so_88055_tt_38925 | signoff | 1.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.1 | last meaningful line 2.3 h ago (72/88 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 66587.6 last 66587.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_2_route | 14.2 | last meaningful line 0.3 h ago (1288/1289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | tt_setup_measure | 4.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 102211 last 102211 rows 222 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 14.3 | drt_violations best 40897 last 40897 rows 3 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | tt_setup_repair | 4.0 | repair_Violations best 493 last 493 rows 15 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 78794.3 last 78794.3 rows 161 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | tt_setup_repair | 4.0 | repair_TNS best 2259.49 last 2259.49 rows 205 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 5_1_grt | 4.1 | grt_hold_TNS best 14877 last 14877 rows 4 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 5_1_grt | 4.4 | last meaningful line 1.5 h ago (314/1320 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 1.8 h ago (67/67 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 14.6 | repair_TNS best 70110.3 last 70110.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (9009/9009 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dtrial-psm-3960785 | dtrial-psm | driver | 0.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dtrial-psm-3979676 | dtrial-psm | driver | 0.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dtrial-psm-3994359 | dtrial-psm | driver | 0.5 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 0.9 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-1339670-2814 | 1339670 | a878cad77fce | 1.1 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-162889-8943 | 162889 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc2 | otc-2075813-8493 | 2075813 | a878cad77fce | 1.0 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2162272-31743 | 2162272 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2196169-18574 | 2196169 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2211431-839 | 2211431 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2218727-20830 | 2218727 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2253613-7590 | 2253613 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2329317-13231 | 2329317 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2452339-31966 | 2452339 | a878cad77fce | 0.9 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3118424-29101 | 3118424 | a878cad77fce | 0.8 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3202623-12166 | 3202623 | a878cad77fce | 0.8 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3551558-1757 | 3551558 | a878cad77fce | 0.6 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-47412-16173 | 47412 | a878cad77fce | 1.3 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-850062-21320 | 850062 | a878cad77fce | 0.1 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-905914-19427 | 905914 | a878cad77fce | 0.0 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-951391-22467 | 951391 | a878cad77fce | 0.0 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-963216-3686 | 963216 | witness | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-964346-25304 | 964346 | a878cad77fce | 0.0 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-987611-10348 | 987611 | a878cad77fce | 0.0 | last meaningful line -0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t13_2 | tiles_tiles_r23_T_t13_2 | drt | 0.3 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t14_17 | tiles_tiles_r23_T_t14_17 | drt | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_14 | tiles_tiles_r23_T_t15_14 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_21 | tiles_tiles_r23_T_t15_21 | drt | 0.3 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_7 | tiles_tiles_r23_T_t15_7 | drt | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_2 | tiles_tiles_r23_T_t21_2 | drt | 0.3 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_3 | tiles_tiles_r23_T_t21_3 | drt | 0.3 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_2 | tiles_tiles_r23_T_t3_2 | drt | 0.3 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (1712/1712 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1132/1132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 106780 last 106780 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6498/6498 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | tt_setup_repair | 3.8 | repair_TNS best 2496.92 last 2496.92 rows 3 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | tt_setup_repair | 4.3 | repair_TNS best 6916.14 last 6916.14 rows 18 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 55288.6 last 55288.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | tt_setup_measure | 2.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 2828.97 last 2828.97 rows 226 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | tt_setup_repair | 2.2 | repair_TNS best 2238.24 last 2238.24 rows 61 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-gunit__t1-246989 | gunit__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_host_w-4026470 | hd_host_w | pregrt_ff_hold | 1.0 | repair_TNS best 530.848 last 530.848 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_tile-3805738 | hd_tile | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (311/313 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 2.3 | last meaningful line 0.1 h ago (1144/1144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.6 | overflow best 0.2983 last 0.4603 rows 815 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 50.4 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-1196767 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_2_place_iop | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-1200412 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 2_4_floorplan_pdn | 0.0 | last meaningful line -0.0 h ago (352/352 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1221709-24426 | 1221709 | merged_gds_drc | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-1257698-3576 | 1257698 | m_tt | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-247924-24604 | 247924 | iter0 | 0.7 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | qctiming-c2-coll_core-1191136 | qctiming-c2-coll_core | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | qctiming-c2-coll_core-1255933 | qctiming-c2-coll_core | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_933146_ff_42418 | so_933146_ff_42418 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | so_933146_tt_42418 | so_933146_tt_42418 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 12.6 | last meaningful line 0.3 h ago (1293/2298 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 2.0 h ago (70/106 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 109713 last 109713 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 101651 last 101651 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 101651 last 101651 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 11.8 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | tt_setup_repair | 3.6 | repair_TNS best 106819 last 106819 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 4.3 | last meaningful line 0.3 h ago (72/84 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 108794 last 108794 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | tt_setup_repair | 3.7 | repair_TNS best 3231.93 last 3231.93 rows 156 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | tt_setup_repair | 3.7 | repair_TNS best 50828.6 last 50828.6 rows 695 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 50896.2 last 50896.2 rows 635 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.2 h ago (1287/1288 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (7182/7182 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 4.4 | repair_Violations best 6260 last 6260 rows 70 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (8605/8605 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 6.0 | last meaningful line 0.3 h ago (318/1322 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (307/308 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 0.3 h ago (78/78 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_5_place_dp | 4.4 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7528/7528 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (5252/5252 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | postcts_gate_FF | 12.6 | last meaningful line -0.0 h ago (22913/22913 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | postcts_gate_FF | 12.0 | last meaningful line -0.0 h ago (36145/36145 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | hat_gate_after_FF | 11.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 11.9 | drt_violations best 89605 last 89605 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 11.9 | last meaningful line 0.1 h ago (281/281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (5966/5966 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 12.4 | repair_TNS best 2.04629e+06 last 2.04629e+06 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.4 | last meaningful line 2.0 h ago (83/83 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (70/70 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | tt_setup_repair_grt | 8.1 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.0 h ago (70/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 791.706 last 791.706 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_1_grt | 7.5 | last meaningful line 0.2 h ago (1282/2293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6728/6728 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 10.7 | last meaningful line 2.2 h ago (1288/2307 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 8.2 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_1_grt | 8.0 | last meaningful line 0.5 h ago (1283/2305 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 56208 last 56208 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 82776.5 last 82776.5 rows 134 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.2 h ago (1280/2288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 22021 last 22021 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 12.3 | drt_violations best 199 last 232 rows 30 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | tt_setup_repair | 3.4 | repair_Violations best 6826 last 6833 rows 54 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_5_place_dp | 6.1 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (7405/7405 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (9477/9477 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-2881622 | ot_s81sl_leaf__t30 | pregrt_ff_hold | 1.2 | repair_TNS best 571580 last 571580 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 8.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2204492 | serdes__t1 | 3_3_place_gp | 1.8 | overflow best 0.4028 last 0.4028 rows 87 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | otc-2224572-18168 | 2224572 | extract | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-3505166-2624 | 3505166 | merged_1 | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | otc-3916148-18391 | 3916148 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | tt_setup_repair | 6.9 | repair_TNS best 13256.7 last 13256.7 rows 375 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | tt_setup_repair | 7.0 | repair_TNS best 10963.9 last 10963.9 rows 394 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 122633 last 122633 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 12.7 | last meaningful line 0.1 h ago (1175/1175 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 100528 last 100528 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 78016.4 last 78016.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 66945.3 last 66945.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 28160 last 28160 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 10.0 | last meaningful line 0.5 h ago (275/276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 9.7 | last meaningful line 0.3 h ago (166/166 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 12.5 | last meaningful line 0.5 h ago (284/1290 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 10.1 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_1_grt | 11.3 | last meaningful line 0.3 h ago (154/154 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | postcts_gate_FF | 12.5 | last meaningful line 0.0 h ago (2183/2183 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | postcts_gate_FF | 11.3 | last meaningful line 0.0 h ago (484/484 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 9.9 | drt_violations best 129926 last 129926 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 68.7 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 3.8 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 4.6 |  | NO-DATA: no log found |  |
| intel1 | otc-3115888-13854 | 3115888 | 5b326fa32668 | 1.6 | last meaningful line 0.0 h ago (341/342 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | otc-3905640-22185 | 3905640 | deck_pin | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | diecomp-calign-arr-FF | diecomp-calign-arr-FF | combo_FF | 0.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | diecomp-calign-arr-TT | diecomp-calign-arr-TT | combo_TT | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | diecomp-reexport-hd_ctl | diecomp-reexport-hd_ctl | abstract_exact | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | diecomp-reexport-hd_lep0N_w | diecomp-reexport-hd_lep0N_w | abstract_exact | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | diecomp-reexport-hd_mesh | diecomp-reexport-hd_mesh | abstract_exact | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | postcts_gate_FF | 16.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_2_route | 9.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_2_route | 9.5 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 11.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 46.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | 5_1_grt | 2.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_1_grt | 11.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 17.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 16.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 16.3 | last meaningful line 0.1 h ago (2134/2140 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 40.8 | drt_violations best 85 last 89 rows 42 | before-window best 114, window best 85 | PROGRESS: drt_violations improved 25.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.2 | repair_Violations best 0 last 0 rows 32 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | tt_setup_repair_grt | 6.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 17.3 | drt_violations best 7486 last 7486 rows 4 | before-window best 221526, window best 7486 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 10.5 | drt_violations best 6 last 6 rows 43 | before-window best 70384, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 14.4 | drt_violations best 2 last 2 rows 55 | before-window best 3, window best 2 | PROGRESS: drt_violations improved 33.3 % in window |  |
| epyc7 | dpkit-hd_spn-4182931 | hd_spn | pregrt_ff_hold | 0.8 | repair_TNS best 0 last 0 rows 352 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 4_1_cts | 4.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 4_1_cts | 3.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_1_grt | 1.5 | grt_overflow best 0 last 17 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 12.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 353 last 353 rows 17 | before-window best 108141, window best 353 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | tt_setup_repair | 3.3 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 17.5 | drt_violations best 1038 last 5547 rows 18 | before-window best 1718, window best 1038 | PROGRESS: drt_violations improved 39.6 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 23.6 | drt_violations best 63412 last 63412 rows 1 | before-window best 63412, window best 63412 | PROGRESS: drt_violations: active iteration at 17517 < best completed total 63412 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 31.3 | drt_violations best 6277 last 6277 rows 24 | before-window best 6520, window best 6277 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 17.0 | drt_violations best 90049 last 90049 rows 7 | before-window best 98737, window best 90049 | PROGRESS: drt_violations improved 8.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 12.2 | drt_violations best 8025 last 8025 rows 10 | before-window best 109865, window best 8025 | PROGRESS: drt_violations improved 92.7 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 14.8 | drt_violations best 100446 last 100446 rows 1 | before-window best 100446, window best 100446 | PROGRESS: drt_violations: active iteration at 40367 < best completed total 100446 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 12.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 11.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 12.6 | repair_TNS best 0 last 0 rows 1097 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 12.5 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 9.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 43.7 | drt_violations best 157705 last 157705 rows 7 | before-window best 169032, window best 157705 | PROGRESS: drt_violations improved 6.7 % in window |  |

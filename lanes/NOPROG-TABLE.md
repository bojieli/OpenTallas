# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-STUCK': 1, 'NO-PROGRESS': 9, 'UNSIGNABLE': 2, 'GRT-LABEL': 18, 'YOUNG': 206, 'NO-DATA': 42, 'KEEP': 7, 'EXCLUDED': 2, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 63.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 60.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | tt_setup_repair | 4.3 | last meaningful line 0.0 h ago (81/81 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -301.95 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | tt_setup_repair | 4.3 | repair_TNS best 132785 last 132785 rows 48 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -411.24 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 59.6 | drt_violations best 4 last 4 rows 56 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 50.2 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 53.7 | drt_violations best 4307 last 6818 rows 22 | before-window best 4307, window best 6818 | NO-PROGRESS: drt_violations best 6818 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 53.7 | last meaningful line 26.2 h ago (288/1371 lines) | NO-PROGRESS: no new non-iteration log line for 26.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 53.7 | last meaningful line 45.0 h ago (281/1369 lines) | NO-PROGRESS: no new non-iteration log line for 45.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 53.6 | last meaningful line 44.3 h ago (282/1357 lines) | NO-PROGRESS: no new non-iteration log line for 44.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 56.7 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 56.6 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:110121 -> 10:2199 | GRT-LABEL: DESIGN-FAIL: overflow 2199 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 9.6 | grt rounds 3 overflow 5:109429 -> 10:7828 -> 15:6220 | GRT-LABEL: DESIGN-FAIL: overflow 7828 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:17494 -> 10:16537 | GRT-LABEL: DESIGN-FAIL: overflow 16537 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 4.4 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 31.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 19.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 15.4 | grt rounds 5 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 10.6 | grt rounds 2 overflow 5:45412 -> 10:43096 | GRT-LABEL: DESIGN-FAIL: overflow 43096 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 10.3 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 12.3 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 11.3 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 9.6 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (8664/8664 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 9.2 | last meaningful line 3.5 h ago (1287/2318 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 132111 last 132111 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 69337.6 last 69337.6 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 9.1 | last meaningful line 0.7 h ago (1290/2302 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | tt_setup_repair | 2.2 | repair_TNS best 45477.5 last 45477.5 rows 98 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 7.7 | last meaningful line 1.2 h ago (1287/2320 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 182970 last 182970 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 35435.1 last 35435.1 rows 293 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 40418.3 last 40418.3 rows 265 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (1281/2289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 8.0 | repair_TNS best 58744 last 58744 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 81233.5 last 81233.5 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | tt_setup_repair_grt | 5.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | tt_setup_repair | 4.3 | repair_TNS best 4891.08 last 4891.08 rows 383 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | tt_setup_repair | 5.0 | repair_TNS best 21975.9 last 21975.9 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | pregrt_ff_hold | 5.2 | repair_Violations best 952 last 952 rows 4 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 6_report | 16.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_1_grt | 7.9 | repair_TNS best 68.033 last 68.033 rows 4 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 9.3 | drt_violations best 4155 last 4155 rows 12 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 8.0 | repair_TNS best 64.216 last 64.216 rows 2 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 13.2 | last meaningful line 0.3 h ago (307/308 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 0.3 | last meaningful line 0.1 h ago (1123/1123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-eco_1-991448 | eco2-eco_1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 269986 last 269986 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 14.7 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 11.9 | last meaningful line 0.1 h ago (2693/2708 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 7.9 | last meaningful line 0.2 h ago (1289/2294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_1_grt | 5.9 | last meaningful line -0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 9.2 | last meaningful line 0.1 h ago (284/286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2330162 | ot_s81sl_leaf__t36 | 3_3_place_gp | 2.6 | overflow best 0.2966 last 0.3981 rows 445 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2584143 | serdes__t1 | 3_3_place_gp | 2.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | postcts_gate_FF | 11.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_c-881272 | sle_su_c | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-4172725 | slw_st_a_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-864639 | slw_su_c | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-864155 | slw_su_c | synth_odb_v | 0.1 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | ot-canary-988293 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-131298-24256 | 131298 | fc0e0d70a653 | 0.8 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-303925-26493 | 303925 | slim | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-3128754-5132 | 3128754 | b2cf3c7c8019 | 2.0 | last meaningful line 0.2 h ago (263/263 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-3733517-29677 | 3733517 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3733586-29539 | 3733586 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3775568-29582 | 3775568 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3978724-17811 | 3978724 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-817811-18475 | 817811 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_4158823_pg_95010 | so_4158823_pg_95010 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_4163039_ff_83725 | so_4163039_ff_83725 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | so_4163039_tt_83725 | so_4163039_tt_83725 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | so_4164850_ff_89428 | so_4164850_ff_89428 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | so_4164850_tt_89428 | so_4164850_tt_89428 | signoff | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | so_513469_ff_22188 | so_513469_ff_22188 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | so_513469_tt_22188 | so_513469_tt_22188 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | so_88055_ff_38925 | so_88055_ff_38925 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | so_88055_tt_38925 | so_88055_tt_38925 | signoff | 0.9 |  | NO-DATA: empty log |  |
| epyc2 | diecomp-pdn-probe | diecomp-pdn-probe | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.8 | last meaningful line 2.0 h ago (72/87 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 66587.6 last 66587.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_2_route | 14.0 | last meaningful line 0.1 h ago (1287/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 42957.4 last 42957.4 rows 755 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 117769 last 117769 rows 186 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 14.0 | drt_violations best 40897 last 40897 rows 3 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 42957.4 last 42957.4 rows 740 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 93390.4 last 93390.4 rows 127 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 3113.5 last 3113.5 rows 140 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 5_1_grt | 3.8 | repair_TNS best 17874.3 last 17874.3 rows 4 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 5_1_grt | 4.1 | last meaningful line 1.3 h ago (314/1320 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_5_place_dp | 3.9 | last meaningful line 1.5 h ago (67/67 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 14.4 | repair_TNS best 70110.3 last 70110.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 3.6 | last meaningful line 0.3 h ago (8941/8941 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dtrial-psm-3960785 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-3979676 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-3994359 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 0.7 | last meaningful line 0.1 h ago (242/242 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-1339670-2814 | 1339670 | d9a572df28df | 0.8 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-162889-8943 | 162889 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-2075813-8493 | 2075813 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2162272-31743 | 2162272 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2190197-29849 | 2190197 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2196169-18574 | 2196169 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2211431-839 | 2211431 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2218727-20830 | 2218727 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2253613-7590 | 2253613 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2329317-13231 | 2329317 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2452339-31966 | 2452339 | d9a572df28df | 0.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-2525829-28475 | 2525829 | d9a572df28df | 0.6 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-2949760-27073 | 2949760 | d9a572df28df | 0.6 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-3059264-12952 | 3059264 | d9a572df28df | 0.6 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | otc-3118424-29101 | 3118424 | d9a572df28df | 0.5 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-3202623-12166 | 3202623 | d9a572df28df | 0.5 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-3551558-1757 | 3551558 | d9a572df28df | 0.4 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3781605-9025 | 3781605 | d9a572df28df | 1.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | otc-3996327-20644 | 3996327 | shorts | 2.3 |  | NO-DATA: empty log |  |
| epyc2 | otc-47412-16173 | 47412 | d9a572df28df | 1.0 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t13_2 | tiles_tiles_r23_T_t13_2 | drt | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_14 | tiles_tiles_r23_T_t15_14 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_21 | tiles_tiles_r23_T_t15_21 | drt | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_7 | tiles_tiles_r23_T_t15_7 | drt | 0.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_2 | tiles_tiles_r23_T_t21_2 | drt | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_25 | tiles_tiles_r23_T_t21_25 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_3 | tiles_tiles_r23_T_t21_3 | drt | 0.1 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_2 | tiles_tiles_r23_T_t3_2 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1079/1079 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 106780 last 106780 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | tt_setup_repair | 3.6 | repair_TNS best 3641.8 last 3641.8 rows 389 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | tt_setup_repair | 4.1 | repair_TNS best 14778.9 last 14778.9 rows 314 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | tt_setup_repair | 3.5 | repair_TNS best 627.476 last 627.476 rows 80 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 5492.67 last 5492.67 rows 59 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 17180.3 last 17180.3 rows 96 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 29002 last 29002 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 26328.6 last 26328.6 rows 74 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_core-2551510 | coll_core | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-gunit__t1-246989 | gunit__t1 | 3_2_place_iop | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_host_w-4026470 | hd_host_w | tt_setup_repair | 0.7 | repair_TNS best 5998.24 last 5998.24 rows 167 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-hd_spn-4182931 | hd_spn | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3006/3006 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3805738 | hd_tile | tt_setup_measure | 0.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1254227 | kv3_pv_v7e | 3_5_place_dp | 2.6 | last meaningful line 0.3 h ago (159/159 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 2.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.4 | overflow best 0.2983 last 0.4699 rows 762 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 50.1 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-3534650 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-552806 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-557610 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 3_5_place_dp | 0.2 | repair_Violations best 6 last 18 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-547226 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 3_3_place_gp | 0.2 | overflow best 0.0909 last 0.0909 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-247924-24604 | 247924 | iter0 | 0.4 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_933146_ff_42418 | so_933146_ff_42418 | merged_gds_drc | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_933146_tt_42418 | so_933146_tt_42418 | merged_gds_drc | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 12.4 | last meaningful line 0.1 h ago (1293/1295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | tt_setup_repair | 3.3 | repair_TNS best 197.241 last 197.241 rows 56 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 1.8 h ago (70/102 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 12.037 last 12.037 rows 66 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | tt_setup_measure | 3.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | tt_setup_measure | 3.5 | last meaningful line -0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 11.6 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 4.1 | last meaningful line 0.0 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 108794 last 108794 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 22409.6 last 22409.6 rows 15 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 52368.1 last 52368.1 rows 562 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 55534.7 last 55534.7 rows 488 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_Violations best 60 last 60 rows 19 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 5125.41 last 5125.41 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 10.1 | last meaningful line 0.3 h ago (1285/1286 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (7069/7069 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 4.2 | repair_Violations best 13044 last 13044 rows 37 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (8360/8360 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 5.7 | last meaningful line 0.0 h ago (318/320 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | tt_setup_repair | 3.1 | repair_Viol best 70 last 70 rows 80 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 3_5_place_dp | 3.7 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 3_5_place_dp | 3.8 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7491/7491 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (5224/5224 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | postcts_gate_FF | 12.4 | last meaningful line 0.1 h ago (4897/4897 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | postcts_gate_FF | 11.8 | last meaningful line 0.1 h ago (793/793 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_1_grt | 11.5 | last meaningful line 0.3 h ago (1045/1062 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 11.7 | drt_violations best 89605 last 89605 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | hat_gate_after_TT | 4.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 11.6 | last meaningful line 0.2 h ago (151/151 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (5939/5939 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 12.2 | repair_TNS best 2.04629e+06 last 2.04629e+06 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 4.2 | last meaningful line 1.8 h ago (83/83 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (70/70 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (4490/4490 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (3473/3476 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 13629 last 13629 rows 85 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (1166/1166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6661/6661 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 10.4 | last meaningful line 2.0 h ago (1288/2305 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_1_grt | 7.7 | last meaningful line 0.2 h ago (1283/2296 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 56208 last 56208 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 226737 last 226737 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_1_grt | 7.0 | last meaningful line -0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 10.4 | drt_violations best 101839 last 101839 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 201 last 201 rows 16 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | tt_setup_repair | 3.1 | repair_Violations best 25520 last 25520 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_5_place_dp | 5.8 | last meaningful line 0.5 h ago (161/161 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (7403/7403 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (9450/9450 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-2881622 | ot_s81sl_leaf__t30 | pregrt_ff_hold | 1.0 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | tt_setup_measure_grt | 7.9 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2204492 | serdes__t1 | 3_3_place_gp | 1.6 | overflow best 0.8487 last 0.8596 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2224572-18168 | 2224572 | extract | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3505166-2624 | 3505166 | def | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_1984824_pg_73676 | so_1984824_pg_73676 | - | 1.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | tt_setup_repair | 6.6 | repair_TNS best 20144.1 last 20144.1 rows 293 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | tt_setup_repair | 6.7 | repair_TNS best 25091 last 25091 rows 302 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 122633 last 122633 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 12.4 | last meaningful line 0.1 h ago (1172/1172 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 9.7 | repair_TNS best 100528 last 100528 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 78016.4 last 78016.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 66945.3 last 66945.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 28160 last 28160 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 9.8 | last meaningful line 0.3 h ago (275/276 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 9.5 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 9.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (79/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_1_grt | 11.1 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | postcts_gate_FF | 12.2 | last meaningful line 0.0 h ago (1929/1929 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | postcts_gate_FF | 11.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 9.7 | drt_violations best 129926 last 129926 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 68.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 3.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 4.4 |  | NO-DATA: no log found |  |
| intel1 | otc-3115888-13854 | 3115888 | 5b326fa32668 | 1.3 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | otc-3905640-22185 | 3905640 | deck_pin | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (1173/1173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | postcts_gate_TT | 15.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_2_route | 9.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_2_route | 9.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 11.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 46.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | 5_1_grt | 1.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_1_grt | 11.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 17.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 16.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_1_grt | 7.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 0 last 0 rows 16 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 16.1 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 40.5 | drt_violations best 85 last 89 rows 42 | before-window best 117, window best 85 | PROGRESS: drt_violations improved 27.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 7.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.9 | repair_Violations best 0 last 0 rows 32 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | tt_setup_repair_grt | 5.9 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 17.1 | drt_violations best 32782 last 32782 rows 3 | before-window best 221526, window best 32782 | PROGRESS: drt_violations improved 85.2 % in window |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 7.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 10.2 | drt_violations best 6 last 6 rows 43 | before-window best 70384, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 14.1 | drt_violations best 2 last 2 rows 55 | before-window best 9, window best 2 | PROGRESS: drt_violations improved 77.8 % in window |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 4_1_cts | 4.0 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_1_grt | 1.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 12.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 484 last 484 rows 16 | before-window best 108141, window best 484 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 17.3 | drt_violations best 1038 last 5547 rows 18 | before-window best 2810, window best 1038 | PROGRESS: drt_violations improved 63.1 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 23.4 | drt_violations best 63412 last 63412 rows 1 | before-window best 63412, window best 63412 | PROGRESS: drt_violations: active iteration at 24456 < best completed total 63412 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 31.1 | drt_violations best 6277 last 6277 rows 24 | before-window best 6520, window best 6277 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 16.7 | drt_violations best 90049 last 90049 rows 7 | before-window best 98737, window best 90049 | PROGRESS: drt_violations improved 8.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 12.0 | drt_violations best 8025 last 8025 rows 10 | before-window best 109865, window best 8025 | PROGRESS: drt_violations improved 92.7 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 14.6 | drt_violations best 100446 last 100446 rows 1 | before-window best 100446, window best 100446 | PROGRESS: drt_violations: active iteration at 40367 < best completed total 100446 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 12.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 11.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 6.7 | repair_Violations best 52749 last 52749 rows 15 | before-window best 404630, window best 52749 | PROGRESS: repair_Violations improved 87.0 % in window |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 12.4 | repair_TNS best 0 last 0 rows 1039 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 12.3 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 9.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 43.4 | drt_violations best 157705 last 157705 rows 7 | before-window best 169032, window best 157705 | PROGRESS: drt_violations improved 6.7 % in window |  |

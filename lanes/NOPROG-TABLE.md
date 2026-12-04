# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 16, 'YOUNG': 221, 'NO-DATA': 49, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 14.1 | last meaningful line 10.8 h ago (284/1326 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 48.1 | last meaningful line 20.3 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 61.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 58.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 48.2 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 51.7 | drt_violations best 4307 last 7121 rows 21 | before-window best 4307, window best 7121 | NO-PROGRESS: drt_violations best 7121 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 51.7 | last meaningful line 24.6 h ago (288/1368 lines) | NO-PROGRESS: no new non-iteration log line for 24.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 51.7 | last meaningful line 43.4 h ago (281/1368 lines) | NO-PROGRESS: no new non-iteration log line for 43.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 51.6 | last meaningful line 42.7 h ago (282/1356 lines) | NO-PROGRESS: no new non-iteration log line for 42.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 54.7 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 54.6 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:109429 -> 10:7828 | GRT-LABEL: DESIGN-FAIL: overflow 7828 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 2.4 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 29.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 12.4 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 17.1 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 19.9 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 13.4 | grt rounds 4 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 15.4 | grt rounds 2 overflow 5:46293 -> 10:40224 | GRT-LABEL: DESIGN-FAIL: overflow 40224 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 8.6 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 8.3 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 10.3 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 9.3 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 7.2 | last meaningful line 1.5 h ago (1287/2304 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 954.871 last 954.871 rows 37 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_2_route | 8.3 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | tt_setup_repair | 3.0 | repair_TNS best 1424.18 last 1424.18 rows 231 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 182970 last 182970 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (340/340 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 88159 last 88159 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 11025.7 last 11025.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 34080.5 last 34080.5 rows 39 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 26500.2 last 26500.2 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 95558 last 95558 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_spn-2924102 | hd_spn | 3_3_place_gp | 0.2 | overflow best 0.2689 last 0.2689 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-hd_tile-2900354 | hd_tile | 3_3_place_gp | 0.2 | overflow best 0.5248 last 0.5248 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_2_route | 11.6 | drt_violations best 189252 last 189252 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (304/1311 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (6601/6601 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (9369/9369 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | tt_setup_repair | 3.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-1997632 | ot_s81sl_leaf__t59 | 3_3_place_gp | 0.9 | overflow best 0.3027 last 0.3099 rows 200 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | pregrt_ff_hold | 5.9 | repair_TNS best 201300 last 201300 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 7.3 | drt_violations best 21836 last 21836 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 11.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-2857676 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-kv3_hgcol_o__319.68x1520.64_-3094879 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 3_1_place_gp_skip_io | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2525888-16057 | 2525888 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3075206_ff_34657 | so_3075206_ff_34657 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3075206_tt_34657 | so_3075206_tt_34657 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | diecomp-t4-dump-t75_ctl-2923091 | diecomp-t4-dump-t75_ctl | t75_court_fp | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | diecomp-t4-dump-t75_ctl_fp-2923093 | diecomp-t4-dump-t75_ctl_fp | t75_court_fp | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1920172 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.35 last 0.35 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_2_route | 9.6 | drt_violations best 4574 last 4574 rows 13 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | tt_setup_repair | 4.0 | repair_TNS best 4603.4 last 4603.4 rows 589 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 12.7 | last meaningful line 0.1 h ago (3668/3674 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 9.9 | last meaningful line 0.5 h ago (1289/2298 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 170804 last 170804 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (2916/2931 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | pregrt_ff_hold | 7.2 | repair_TNS best 40720.9 last 40720.9 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2330162 | ot_s81sl_leaf__t36 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1975 last 0.1975 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2584143 | serdes__t1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (351/351 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 9.9 | last meaningful line 0.0 h ago (1910/1913 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | hat_gate_before_TT | 5.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 8.2 | drt_violations best 7 last 7 rows 31 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | generate_abstract | 10.2 | last meaningful line 1.4 h ago (70/70 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2558825-17911 | 2558825 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2615644-22119 | 2615644 | openroad | 0.3 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2616681-4943 | 2616681 | openroad | 0.4 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2616855-6218 | 2616855 | openroad | 0.3 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2617170-18943 | 2617170 | openroad | 0.3 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2617622-5955 | 2617622 | openroad | 0.3 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2618046-13583 | 2618046 | openroad | 0.3 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2674862-8929 | 2674862 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2697970-31832 | 2697970 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2751610-27950 | 2751610 | 112bac378925 | 0.2 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2878000-22638 | 2878000 | 112bac378925 | 0.2 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2896079-22995 | 2896079 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2900015-11113 | 2900015 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2917627-18579 | 2917627 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2934023-27411 | 2934023 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2958094-460 | 2958094 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2996426-7627 | 2996426 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3005040-13200 | 3005040 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3034135-18589 | 3034135 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3128753-30417 | 3128753 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3128754-5132 | 3128754 | 112bac378925 | 0.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1519869_ff_99706 | so_1519869_ff_99706 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1519869_tt_99706 | so_1519869_tt_99706 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv5b623e07-3733063 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.5 h ago (72/83 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 66587.6 last 66587.6 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 12.0 | last meaningful line 0.1 h ago (3613/3638 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 165279 last 165279 rows 49 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 12.0 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 163481 last 163481 rows 53 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 133134 last 133134 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 157921 last 157921 rows 95 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-hd_host_w-3581413 | hd_host_w | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | pregrt_ff_hold | 1.8 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-2862536 | kv3_pc | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_4_place_resized | 1.9 | last meaningful line 0.1 h ago (386/386 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3069122 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 12.4 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | drt0255-clip_base-350773 | drt0255-clip_base | eco2 | 0.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drt0255-clip_on-353144 | drt0255-clip_on | eco2 | 0.2 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drt0255-it0_base-351478 | drt0255-it0_base | eco2 | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-508846 | dtrial-psm | driver | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dtrial-psm-509306 | dtrial-psm | driver | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dtrial-psm-510008 | dtrial-psm | driver | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | eco2-base-399759 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 1.7 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | otc-140769-1444 | 140769 | e2f8e18af4f2 | 0.2 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-162889-8943 | 162889 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-20700-8120 | 20700 | e2f8e18af4f2 | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2628835-6478 | 2628835 | e2f8e18af4f2 | 0.8 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-2702511-31527 | 2702511 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-3481463-1745 | 3481463 | e2f8e18af4f2 | 0.5 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-3877747-19812 | 3877747 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | otc-3878982-27678 | 3878982 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | otc-3893868-7894 | 3893868 | f0936 | 0.4 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3893870-22877 | 3893870 | f0936 | 0.4 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3996327-20644 | 3996327 | macros_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc2 | otc-4116618-22090 | 4116618 | e2f8e18af4f2 | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-4158463-29721 | 4158463 | e2f8e18af4f2 | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-4158564-22558 | 4158564 | e2f8e18af4f2 | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-464948-6773 | 464948 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | otc-475501-695 | 475501 | e2f8e18af4f2 | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_plan | tiles_tiles_r23_T_plan | plan | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-418531 | cbf_q00 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6585/6585 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (72/84 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 84946.8 last 84946.8 rows 127 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 85565 last 85565 rows 232 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 22671.7 last 22671.7 rows 129 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 122096 last 122096 rows 142 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-hd_host_e-327975 | hd_host_e | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (1769/1801 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | tt_setup_repair | 1.6 | repair_Violations best 34219 last 34219 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1254227 | kv3_pv_v7e | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9500/9500 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 3_4_place_resized | 2.0 | repair_Remaining best 45996 last 45996 rows 309 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 3_2_place_iop | 1.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2450715 | sle_ctl | 3_3_place_gp | 2.1 | overflow best 0.0986 last 0.0993 rows 92 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1777331 | sle_st_a_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-861703 | sle_st_a_v2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5904/5904 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.4 | overflow best 0.2983 last 0.4664 rows 330 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | eco2-base-4188648 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1536486-21290 | 1536486 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-1536821-24237 | 1536821 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 83766.2 last 83766.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4033116 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.7 | last meaningful line -0.0 h ago (426/426 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (4385/4385 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (70/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 9.6 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6392/6392 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 4_1_cts | 2.1 | last meaningful line -0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | tt_setup_repair | 2.3 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.3 h ago (71/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | tt_setup_repair | 1.3 | last meaningful line -0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 13.6 | drt_violations best 188 last 225 rows 32 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 13.5 | drt_violations best 1985 last 1985 rows 8 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | postcts_gate_FF | 8.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 123018 last 123018 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 137705 last 137705 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 105920 last 105920 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 186389 last 186389 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6807/6808 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (7647/7647 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (9047/9047 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (7526/7526 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8078/8079 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | tt_setup_repair | 3.7 | repair_Violations best 5449 last 5449 rows 79 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6537/6537 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6135/6135 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3900937 | kv3_pc | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.714 last 0.714 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.6648 last 0.6648 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.2101 last 0.2101 rows 42 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2834715 | kv3_pv_v1e | 3_3_place_gp | 2.0 | overflow best 0.1935 last 0.1935 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | postcts_gate_TT | 10.4 | last meaningful line 0.1 h ago (2434/2434 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-2467380 | ot_s81sl_kv_leaf__t5 | tt_setup_repair | 2.2 | last meaningful line -0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.4 | overflow best 0.2991 last 0.327 rows 1214 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | hat_gate_after_TT | 9.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2247080 | sle_hc0 | 3_3_place_gp | 2.2 | overflow best 0.1931 last 0.1931 rows 46 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | tt_setup_repair_grt | 9.5 | repair_Remaining best 444464 last 444464 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 9.7 | drt_violations best 89605 last 89605 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (1323/1867 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | postcts_gate_TT | 9.6 | last meaningful line 0.2 h ago (91566/91566 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 10.2 | repair_TNS best 2.04629e+06 last 2.04629e+06 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 1.7 | overflow best 0.7113 last 0.7195 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-368227-11616 | 368227 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-386421-11393 | 386421 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ap-ageom-kw-col-h9-r1--t1--cl49d7a23e--pv11dcdcd2-dump-1733186 | col-h9-r1--t1--cl49d7a23e--pv11dcdcd2-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-433021 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-689422 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.2287 last 0.2287 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-733197 | col_h10_r0_p4__t1 | 3_3_place_gp | 0.7 | overflow best 0.3868 last 0.3868 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_1_grt | 5.8 | last meaningful line 0.2 h ago (1283/2287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-696777 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-4184428 | col_h9_r0_p1__t1 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 8.4 | last meaningful line 0.1 h ago (1177/1177 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 178891 last 178891 rows 47 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 3025.38 last 3025.38 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 62860.1 last 62860.1 rows 66 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | hold_gate | 2.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 7.8 | last meaningful line 0.1 h ago (1276/1277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | tt_setup_repair | 2.1 | repair_TNS best 46481.4 last 46481.4 rows 609 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 8.4 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7441/7441 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 2.2 | last meaningful line 0.8 h ago (300/1310 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 21.4 | drt_violations best 63412 last 63412 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_3_place_gp | 3.8 | overflow best 0.0986 last 0.0986 rows 48 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3762192 | kv3_pc | 3_3_place_gp | 1.6 | overflow best 0.2012 last 0.2012 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_5_place_dp | 4.9 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-318528 | kv3_pv_v3 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (6832/6832 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-794871 | kv3_pv_v6n | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2907 last 0.2907 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-651493 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.8 | overflow best 0.3111 last 0.3111 rows 87 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 5.9 | repair_TNS best 445.975 last 445.975 rows 3 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-632231 | serdes__t14 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9642 last 0.9642 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 10.0 | drt_violations best 14494 last 14494 rows 4 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.7 | last meaningful line 1.0 h ago (87/87 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | eco2-fin-1359661 | eco2-fin | 6_report | 0.3 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1572199-17614 | 1572199 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1576035-14170 | 1576035 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | rdsgn-dsdv-sta2 | rdsgn-dsdv-sta2 | rd2 | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1207635_pg_26996 | so_1207635_pg_26996 | pg_check | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3957118_pg_25562 | so_3957118_pg_25562 | pg_check | 1.1 | last meaningful line 0.5 h ago (2013/2013 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | diecomp-e4-hd_tile-ff | diecomp-e4-hd_tile-ff | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | diecomp-e4-hd_tile-tt | diecomp-e4-hd_tile-tt | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 12.6 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 14039.7 last 14039.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | tt_setup_repair | 4.7 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.3 | repair_TNS best 16715.1 last 16715.1 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 5805.94 last 5805.94 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 7.7 | repair_TNS best 100528 last 100528 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 78016.4 last 78016.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | tt_setup_repair | 4.7 | repair_TNS best 76950.1 last 76950.1 rows 75 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 28160 last 28160 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 113221 last 113221 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 943.186 last 943.186 rows 250 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | tt_setup_repair | 2.0 | repair_TNS best 8428.16 last 8428.16 rows 279 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | hat_gate_after_TT | 7.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 7.5 | last meaningful line 0.6 h ago (1323/2666 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | pregrt_ff_hold | 7.8 | repair_TNS best 6171.21 last 6171.21 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 5_1_grt | 12.1 | last meaningful line 0.5 h ago (288/1295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 5_1_grt | 11.8 | last meaningful line 0.8 h ago (288/1295 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 10.3 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (275/277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | postcts_gate_FF | 10.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_1_grt | 9.0 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 7.7 | last meaningful line 0.6 h ago (278/279 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 66.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 2.4 |  | NO-DATA: no log found |  |
| intel1 | eco2-v2-567256 | eco2-v2 | - | 2.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1147060-12779 | 1147060 | shorts | 1.1 |  | NO-DATA: empty log |  |
| intel1 | otc-2379522-13506 | 2379522 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | otc-860890-12301 | 860890 | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 242536 last 242536 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 13.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | postcts_gate_FF | 7.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_1_grt | 7.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 9.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 44.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 9.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 15.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 14.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 14.0 | drt_violations best 53 last 53 rows 13 | before-window best 169172, window best 53 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 38.5 | drt_violations best 85 last 89 rows 42 | before-window best 369, window best 85 | PROGRESS: drt_violations improved 77.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 3.9 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 15.1 | drt_violations best 45647 last 45647 rows 2 | before-window best 221526, window best 45647 | PROGRESS: drt_violations improved 79.4 % in window |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 12.1 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2437025 | serdes__t1 | 3_5_place_dp | 2.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | 4_1_cts | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-677894 | col_h10_r1__t1 | 3_5_place_dp | 0.8 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 5.3 | repair_Violations best 229 last 229 rows 66 | before-window best 361045, window best 229 | PROGRESS: repair_Violations improved 99.9 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 57.6 | drt_violations best 4 last 4 rows 56 | before-window best 13, window best 4 | PROGRESS: drt_violations improved 69.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 15.3 | drt_violations best 1038 last 5547 rows 18 | before-window best 4156, window best 1038 | PROGRESS: drt_violations improved 75.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 29.1 | drt_violations best 6280 last 6280 rows 23 | before-window best 6520, window best 6280 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 14.7 | drt_violations best 91547 last 91547 rows 6 | before-window best 127485, window best 91547 | PROGRESS: drt_violations improved 28.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 10.4 | repair_TNS best 0 last 0 rows 581 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 41.4 | drt_violations best 161824 last 161824 rows 6 | before-window best 182063, window best 161824 | PROGRESS: drt_violations improved 11.1 % in window |  |

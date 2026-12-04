# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 11, 'YOUNG': 203, 'NO-DATA': 32, 'KEEP': 8, 'EXCLUDED': 2, 'PROGRESS': 48}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 13.6 | last meaningful line 10.3 h ago (284/1325 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 47.6 | last meaningful line 20.3 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 61.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 57.5 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:42023 -> 10:42024 | UNSIGNABLE: GRT overflow flat: overflow 42023 at iteration 5 -> 42024 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 47.7 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 51.2 | drt_violations best 4307 last 7121 rows 21 | before-window best 4307, window best 7121 | NO-PROGRESS: drt_violations best 7121 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 51.2 | last meaningful line 24.2 h ago (288/1368 lines) | NO-PROGRESS: no new non-iteration log line for 24.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 51.2 | last meaningful line 43.0 h ago (281/1368 lines) | NO-PROGRESS: no new non-iteration log line for 43.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 51.1 | last meaningful line 42.3 h ago (282/1356 lines) | NO-PROGRESS: no new non-iteration log line for 42.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 54.2 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 54.1 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 1.9 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 28.8 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.9 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 16.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 19.4 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 12.9 | grt rounds 4 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 8.1 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 7.8 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 9.8 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 6.7 | last meaningful line 1.0 h ago (1287/2299 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 54538.9 last 54538.9 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 14277.1 last 14277.1 rows 239 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_2_route | 7.8 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 2235.07 last 2235.07 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 7.1 | last meaningful line 0.7 h ago (1287/2295 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1662687 | col_h9_r0_p4__t1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 182970 last 182970 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 88159 last 88159 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 103338 last 103338 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 52368.1 last 52368.1 rows 562 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 26500.2 last 26500.2 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 7.3 | drt_violations best 95558 last 95558 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | abstract_exact | 12.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 2.9 | last meaningful line 1.5 h ago (301/1311 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_2_route | 11.1 | drt_violations best 189252 last 189252 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (304/306 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6502/6502 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (9312/9312 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (8218/8218 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t59-1997632 | ot_s81sl_leaf__t59 | 3_3_place_gp | 0.4 | overflow best 0.5848 last 0.5852 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | tt_setup_measure | 5.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 6.8 | drt_violations best 27846 last 27846 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | pregrt_ff_hold | 5.5 | repair_TNS best 210574 last 210574 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | postcts_gate_FF | 10.7 | last meaningful line -0.0 h ago (90265/90265 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1920172 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_2_route | 9.1 | drt_violations best 6742 last 6742 rows 4 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | tt_setup_repair | 3.5 | repair_TNS best 50800.5 last 50800.5 rows 233 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (1289/1291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 51403.8 last 51403.8 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 118588 last 118588 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 170804 last 170804 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (305/1310 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2330162 | ot_s81sl_leaf__t36 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 3.4 | repair_Remaining best 182940 last 182940 rows 239 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 14.6 | drt_violations best 221526 last 221526 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1105/1134 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 7.7 | drt_violations best 39 last 39 rows 20 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | generate_abstract | 9.7 | last meaningful line 0.9 h ago (70/70 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | hfd-east-grown-wide-2314160 | hfd-east-grown-wide | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1127415-30225 | 1127415 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1543250-16878 | 1543250 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2256697-15035 | 2256697 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2368466-11502 | 2368466 | 112bac378925 | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2379278-4805 | 2379278 | 112bac378925 | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2387241-11147 | 2387241 | 112bac378925 | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2401919-17148 | 2401919 | 112bac378925 | 0.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3711829-23487 | 3711829 | shorts | 2.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-921694-554 | 921694 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-956819-32577 | 956819 | openroad | 1.1 | last meaningful line 0.8 h ago (24/24 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-957512-19781 | 957512 | openroad | 1.1 | last meaningful line 0.8 h ago (24/24 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | so_1519869_ff_99706 | so_1519869_ff_99706 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_1519869_tt_99706 | so_1519869_tt_99706 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_936238_pg_52773 | so_936238_pg_52773 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7995/7995 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv5b623e07-3733063 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.1 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 8115.17 last 8115.17 rows 203 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 11.5 | repair_Remaining best 58620 last 58620 rows 263 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 11.5 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (6825/6825 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-2862536 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 3_3_place_gp | 1.4 | overflow best 0.2028 last 0.2028 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3069122 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.204 last 0.204 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 11.9 | repair_TNS best 23570.2 last 23570.2 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v4n-3318549 | kv3_pv_v4n | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v5ne-2668938 | kv3_pv_v5ne | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (119/119 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | drt0255-A-4089363 | drt0255-A | eco2 | 1.2 | last meaningful line 0.1 h ago (1256/1256 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | drt0255-C-4114146 | drt0255-C | eco2 | 1.2 | last meaningful line 0.2 h ago (1254/1254 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dtrial-psm-3370283 | dtrial-psm | driver | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dtrial-psm-3373267 | dtrial-psm | driver | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dtrial-psm-3381162 | dtrial-psm | driver | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dtrial-psm-3382846 | dtrial-psm | driver | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 1.2 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | otc-1488874-15130 | 1488874 | 4416d20cf0e4 | 0.7 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-2628835-6478 | 2628835 | a5ea4f0eb40c | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-2702511-31527 | 2702511 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-3167717-4368 | 3167717 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3180728-18605 | 3180728 | a5ea4f0eb40c | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3253346-10922 | 3253346 | a5ea4f0eb40c | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3383405-24970 | 3383405 | a5ea4f0eb40c | 0.0 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3401246-21427 | 3401246 | a5ea4f0eb40c | 0.0 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3407318-20679 | 3407318 | a5ea4f0eb40c | 0.0 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3413676-2095 | 3413676 | a5ea4f0eb40c | 0.0 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | qc-sc-seam-margin-3nm-1203 | qc-sc-seam-margin-3nm | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl870de686-418531 | cbf_q00 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-293299 | cbn_q00 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-457359 | cbn_q00 | 3_3_place_gp | 0.7 | overflow best 0.0991 last 0.0991 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (72/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7222/7222 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7186/7186 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_Remaining best 110700 last 110700 rows 54 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1342988 | coll_core | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_host_e-327975 | hd_host_e | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (259/1296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6755/6755 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-3264086 | kv3_hg_v1p5 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2311875 | kv3_hg_v3 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1254227 | kv3_pv_v7e | 1_synth | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9398/9398 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 3_3_place_gp | 1.5 | overflow best 0.8231 last 0.8231 rows 60 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2437025 | serdes__t1 | 3_3_place_gp | 1.8 | overflow best 0.3704 last 0.3704 rows 90 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.968 last 0.968 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2450715 | sle_ctl | 3_3_place_gp | 1.6 | overflow best 0.2286 last 0.6251 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-861703 | sle_st_a_v2 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.9 | overflow best 0.2983 last 0.4793 rows 187 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2387022 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.9 | last meaningful line 0.1 h ago (1518/1518 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | eco2-base-4188648 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2103888_pg_16827 | so_2103888_pg_16827 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2103948_pg_29612 | so_2103948_pg_29612 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 67335.7 last 67335.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 83766.2 last 83766.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-4033116 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.8824 last 0.8988 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (3996/3996 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-3232032 | col_h10_r0_p4__t1 | 3_3_place_gp | 1.4 | overflow best 0.3741 last 0.3741 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 16 last 46 rows 9 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | hat_gate_after_FF | 9.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (1029/1029 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 3_3_place_gp | 1.6 | overflow best 0.428 last 0.428 rows 19 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 5887.05 last 5887.05 rows 198 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 13.1 | drt_violations best 188 last 238 rows 19 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 2683 last 2683 rows 5 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_1_grt | 7.6 | last meaningful line 0.0 h ago (3435/3467 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 9.3 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 11.9 | drt_violations best 165 last 179 rows 25 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (7586/7586 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (8974/8974 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (7468/7468 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (8006/8007 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | tt_setup_repair | 3.2 | repair_Violations best 20823 last 20823 rows 24 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v3-1250214 | kv3_hg_v3 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6223/6223 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (6046/6046 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3900937 | kv3_pc | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7862 last 0.7872 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.7 | overflow best 0.8346 last 0.8346 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2834715 | kv3_pv_v1e | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 14.9 | last meaningful line 1.8 h ago (310/1320 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | postcts_gate_FF | 9.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-2467380 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5296/5296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 5.9 | overflow best 0.2991 last 0.3151 rows 1129 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (2050/2050 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2247080 | sle_hc0 | 3_3_place_gp | 1.7 | overflow best 0.7718 last 0.7718 rows 27 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_1_grt | 9.0 | last meaningful line 0.0 h ago (1095/1101 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 9.2 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | postcts_gate_TT | 9.1 | last meaningful line -0.0 h ago (55672/55672 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 9.7 | repair_TNS best 2.04629e+06 last 2.04629e+06 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 1.7 | overflow best 0.6261 last 0.6261 rows 28 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3936947 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7438 last 0.7803 rows 27 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-258693-1761 | 258693 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-433021 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9954 last 0.9954 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-689422 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3306 last 3306 rows 1396 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-733197 | col_h10_r0_p4__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-677894 | col_h10_r1__t1 | 3_2_place_iop | 0.3 | last meaningful line -0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-675875 | col_h10_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4577 last 0.4577 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-696777 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-4184428 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 7.9 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 81233.5 last 81233.5 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 23187.8 last 23187.8 rows 239 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.0 h ago (1147/1147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 94533.1 last 94533.1 rows 232 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 33848 last 33848 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 9.6 | drt_violations best 59026 last 59026 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7070/7070 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 1.7 | last meaningful line 0.3 h ago (300/1306 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 20.9 | drt_violations best 63412 last 63412 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_3_place_gp | 3.3 | overflow best 0.0986 last 0.0986 rows 48 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3762192 | kv3_pc | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_5_place_dp | 4.4 | last meaningful line 2.0 h ago (66/66 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-318528 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8976 last 0.8976 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-794871 | kv3_pv_v6n | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-651493 | ot_s81sl_leaf__t30 | 3_3_place_gp | 0.3 | overflow best 0.7179 last 0.7297 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (1314/1429 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-632231 | serdes__t14 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (501/501 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 9.5 | drt_violations best 29906 last 29906 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.2 | last meaningful line 0.5 h ago (87/87 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-3962008 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2733618-26113 | 2733618 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_3735756_pg_12256 | so_3735756_pg_12256 | pg_check | 1.1 | last meaningful line 0.5 h ago (1016/1016 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | so_3957118_pg_25562 | so_3957118_pg_25562 | pg_check | 0.6 | last meaningful line 0.1 h ago (2013/2013 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 12.1 | drt_violations best 100446 last 100446 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 9.8 | repair_TNS best 14039.7 last 14039.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.1 | last meaningful line 1.8 h ago (73/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.2 | last meaningful line 1.5 h ago (73/85 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.8 | repair_TNS best 16715.1 last 16715.1 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 5805.94 last 5805.94 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 100528 last 100528 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 78016.4 last 78016.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 28160 last 28160 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 33425.5 last 33425.5 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 66873.2 last 66873.2 rows 63 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 7.3 | last meaningful line 0.2 h ago (1311/2262 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | tt_setup_repair | 7.3 | repair_TNS best 796.44 last 796.44 rows 474 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 9.9 | repair_TNS best 268.922 last 268.922 rows 465 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 8.8 | last meaningful line 2.8 h ago (281/1291 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 5_1_grt | 11.6 | last meaningful line 0.0 h ago (288/289 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 5_1_grt | 11.3 | last meaningful line 0.3 h ago (288/1292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 9.8 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_1_grt | 8.6 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | hat_gate_after_TT | 9.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 66.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | eco2-v2-567256 | eco2-v2 | - | 1.9 |  | NO-DATA: no log found |  |
| intel1 | otc-1147060-12779 | 1147060 | deck_pin | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | otc-860890-12301 | 860890 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 242536 last 242536 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 13.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_1_grt | 6.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | tt_setup_repair_grt | 6.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 8.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | pregrt_ff_hold | 6.7 |  | KEEP: /kv3_pv_v5e/pregrt_ff_hold	FRK-HOLDFLOW	HOLDFLOW-1203 temporary: one-row pre-GRT |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 44.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1256758 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 9.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 15.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 13.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 13.5 | drt_violations best 65 last 65 rows 12 | before-window best 169172, window best 65 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 38.0 | drt_violations best 85 last 85 rows 41 | before-window best 820, window best 85 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 12.2 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 8.0 | grt_overflow best 0 last 144 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_1_grt | 9.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 11.6 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3997999 | col_h9_r1__t1 | 3_5_place_dp | 1.2 | repair_Violations best 0 last 0 rows 26 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-4130269 | col_h9_r1__t1 | 3_5_place_dp | 1.1 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 167 last 195 rows 28 | before-window best 104496, window best 167 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t12-1433607 | serdes__t12 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t2-1048056 | serdes__t2 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 57.1 | drt_violations best 4 last 4 rows 56 | before-window best 49, window best 4 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 14.8 | drt_violations best 1038 last 1038 rows 17 | before-window best 4156, window best 1038 | PROGRESS: drt_violations improved 75.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 28.6 | drt_violations best 6280 last 6280 rows 23 | before-window best 6520, window best 6280 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 14.2 | drt_violations best 91547 last 91547 rows 6 | before-window best 127485, window best 91547 | PROGRESS: drt_violations improved 28.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 4.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 7.0 | grt_overflow best 0 last 223 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 40.9 | drt_violations best 161824 last 161824 rows 6 | before-window best 182063, window best 161824 | PROGRESS: drt_violations improved 11.1 % in window |  |

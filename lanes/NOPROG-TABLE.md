# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 13, 'GRT-STUCK': 1, 'GRT-LABEL': 10, 'YOUNG': 210, 'NO-DATA': 41, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3698862 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 230321 last 230321 rows 1 | before-window best 230321, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 12.6 | last meaningful line 9.3 h ago (284/1323 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 46.6 | last meaningful line 20.3 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 67335.7 last 67335.7 rows 1 | before-window best 67335.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 60.0 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 56.3 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 37889.6 last 37889.6 rows 1 | before-window best 37889.6, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 46.7 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 50.2 | drt_violations best 4307 last 7121 rows 21 | before-window best 4307, window best 7121 | NO-PROGRESS: drt_violations best 7121 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 50.2 | last meaningful line 23.4 h ago (288/1367 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 50.2 | last meaningful line 42.2 h ago (281/1368 lines) | NO-PROGRESS: no new non-iteration log line for 42.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 50.1 | last meaningful line 41.5 h ago (282/1355 lines) | NO-PROGRESS: no new non-iteration log line for 41.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 53.2 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 53.1 | last meaningful line 20.6 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 27.8 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.9 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 15.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 5_1_grt | 18.4 | grt rounds 2 overflow 5:81884 -> 10:60412 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 11.7 | grt rounds 4 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | 5_1_grt | 7.1 | grt rounds 2 overflow 5:46656 -> 10:43296 | GRT-LABEL: DESIGN-FAIL: overflow 43296 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 6.8 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 8.8 | grt rounds 2 overflow 5:46138 -> 10:30683 | GRT-LABEL: DESIGN-FAIL: overflow 30683 at round 10 > 1000 |  |
| intel1 | dpkit-serdes__t12-2712553 | serdes__t12 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:4918 -> 10:2382 | GRT-LABEL: DESIGN-FAIL: overflow 2382 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-1799671 | cbn_q01 | 5_2_route | 9.5 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 27338.9 last 27338.9 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.1 h ago (70/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1062845 | col_h10_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 18433.3 last 18433.3 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 88146.8 last 88146.8 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-1863591 | col_h9_r0_p3__t1 | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 43211.5 last 43211.5 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 182970 last 182970 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 88159 last 88159 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-1560809 | col_h9_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-2904112 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 68 last 76 rows 51 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 1.9 | last meaningful line 0.5 h ago (301/1306 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cl2862d491-862604 | kv3_hgi_v2 | 5_2_route | 10.1 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_1_grt | 1.6 | last meaningful line 0.7 h ago (300/1309 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | tt_setup_repair | 1.7 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6061/6062 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3137629 | kv3_pv_v4e | 3_5_place_dp | 1.7 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9162/9162 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8102/8102 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (6321/6322 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 5.8 | drt_violations best 98913 last 98913 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (6191/6191 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | postcts_gate_TT | 9.7 | last meaningful line -0.0 h ago (11273/11273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-715450 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | drt0255-build-86328 | drt0255-build | cmake_build | 0.9 | last meaningful line 0.0 h ago (20630/20630 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | diecomp-t4-dump-t26_fp-1032391 | diecomp-t4-dump-t26_fp | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | diecomp-t4-dump-t35-1052475 | diecomp-t4-dump-t35 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-3992129 | col_h10_r2__t1 | 5_2_route | 8.1 | drt_violations best 72155 last 72155 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 11.2 | last meaningful line 0.2 h ago (2342/2456 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 8.4 | last meaningful line 0.2 h ago (2344/2510 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 51403.8 last 51403.8 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 118588 last 118588 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 170804 last 170804 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-1603517 | dsdv_slice_lepw_mus_LP__t2 | hat_gate_before_FF | 7.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (299/301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (5459/5459 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | tt_setup_repair | 5.7 | repair_Violations best 838 last 838 rows 41 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 13.6 | drt_violations best 221526 last 221526 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | hat_gate_before_FF | 8.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 6.7 | drt_violations best 418 last 418 rows 13 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2882095 | slw_st_a_v2 | generate_abstract | 8.7 | last meaningful line 0.3 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v2__clf4365a62-2139001 | slw_st_a_v2 | abstract_exact | 9.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1040088-18768 | 1040088 | cbr_FF | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1072062-28281 | 1072062 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3711829-23487 | 3711829 | macros_only_13 | 1.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-563753-18433 | 563753 | openroad | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-921694-554 | 921694 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-956819-32577 | 956819 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-957166-9620 | 957166 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-957381-23463 | 957381 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-957512-19781 | 957512 | openroad | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_936238_ff_52773 | so_936238_ff_52773 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_936238_tt_52773 | so_936238_tt_52773 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3305753 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8442 last 0.8442 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (528/528 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv5b623e07-3733063 | col_h10_r0_p4__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_1_grt | 10.5 | last meaningful line 0.8 h ago (1287/2328 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 73 last 83 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 10.5 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3360673 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.327 last 0.327 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1937169 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 164 last 187 rows 23 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4514/4514 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6330/6330 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-2862536 | kv3_pc | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7877 last 0.8451 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3295612 | kv3_pc_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3069122 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v4n-3318549 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6732 last 0.6732 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v5ne-2668938 | kv3_pv_v5ne | 3_3_place_gp | 0.6 | overflow best 0.6331 last 0.6331 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | drt0255-A-4089363 | drt0255-A | eco2 | 0.2 | last meaningful line 0.0 h ago (1117/1117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drt0255-C-4114146 | drt0255-C | eco2 | 0.2 | last meaningful line 0.0 h ago (1117/1117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | drt0255-Hc2b-88458 | drt0255-Hc2b | eco2 | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dtrial-psm-4177010 | dtrial-psm | driver | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | eco2-base-2836543 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc2 | frkdpl-pc5-157338 | frkdpl-pc5 | 3_5_place_dp | 0.1 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | frkdpl-pv6-3743654 | frkdpl-pv6 | 3_5_place_dp | 0.3 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 0.2 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-107309-21336 | 107309 | 3afdd80f74ad | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3381526-18084 | 3381526 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | otc-3567229-4509 | 3567229 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | otc-3703529-13409 | 3703529 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3734986-10779 | 3734986 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3757189-28347 | 3757189 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3779629-23725 | 3779629 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3796010-8022 | 3796010 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3806683-2486 | 3806683 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3820985-1012 | 3820985 | 3afdd80f74ad | 0.3 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-3930671-8283 | 3930671 | 3afdd80f74ad | 0.2 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-426295-27693 | 426295 | probe | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-445472-5606 | 445472 | build_dqreg | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | otc-453956-2765 | 453956 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-455899-13461 | 455899 | or | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | otc-457711-18686 | 457711 | build_base | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | otc-47256-2446 | 47256 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q11__cl5cc92dfe-2463454 | cbn_q11 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (338/338 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Viol best 98 last 98 rows 57 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2729778 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.5199 last 0.5199 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p5-3264086 | kv3_hg_v1p5 | 2_3_floorplan_tapcell | 0.5 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2311875 | kv3_hg_v3 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.0995 last 0.0995 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | rtl_lint | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (356/356 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-2437025 | serdes__t1 | 2_1_floorplan | 0.8 | repair_Viol best 142 last 142 rows 38 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2450715 | sle_ctl | 2_1_floorplan | 0.6 | repair_Viol best 2599 last 2599 rows 1312 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2387022 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.9 | last meaningful line 0.1 h ago (711/711 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | eco2-base-4188648 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2856553-24551 | 2856553 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2103888_ff_16827 | so_2103888_ff_16827 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2103888_tt_16827 | so_2103888_tt_16827 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2103948_ff_29612 | so_2103948_ff_29612 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2103948_tt_29612 | so_2103948_tt_29612 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2965540_pg_38506 | so_2965540_pg_38506 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2965555_pg_26046 | so_2965555_pg_26046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01-2756943 | cbf_q01 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2365441 | cbn_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (8127/8127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 83766.2 last 83766.2 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-3232032 | col_h10_r0_p4__t1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_1_grt | 7.8 | last meaningful line 0.2 h ago (1282/2298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 1_synth | 0.3 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2312047 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.4 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-2310928 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.4 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-647194 | col_h9_r2__t1 | 5_2_route | 11.9 | drt_violations best 22016 last 22016 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 25147 last 25147 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | hat_gate_before_TT | 6.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-829705 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 1014 last 1014 rows 6 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-4118604 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 13360 last 13360 rows 3 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (208/208 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-1916471 | kv3_hg_v1p3__r8c662a835 | 4_1_cts | 0.6 | last meaningful line -0.0 h ago (6762/6762 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-1910730 | kv3_hg_v1p4 | 4_1_cts | 0.6 | last meaningful line -0.0 h ago (6668/6668 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (8569/8569 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-1250214 | kv3_hg_v3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.0999 last 0.0999 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (542/542 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2834715 | kv3_pv_v1e | 1_1_yosys_canonicalize | 0.3 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 5_1_grt | 13.6 | last meaningful line 0.5 h ago (310/1316 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_1_grt | 8.6 | last meaningful line 0.5 h ago (1931/1946 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-2467380 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (150/150 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-373978 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.6 | overflow best 0.2991 last 0.323 rows 912 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_1_grt | 8.0 | last meaningful line -0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2247080 | sle_hc0 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (394/394 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 7.9 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5387/5387 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | postcts_gate_TT | 7.9 | last meaningful line 0.1 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-2265617 | sle_su_c | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | tt_setup_repair | 8.4 | repair_TNS best 48926.2 last 48926.2 rows 2412 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-2242770 | slw_st_a_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2248806 | slw_st_a_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 1_2_yosys | 0.4 | last meaningful line 0.2 h ago (361/361 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3692035-27601 | 3692035 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3692053-16016 | 3692053 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3707049-1384 | 3707049 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3712256-29221 | 3712256 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3716223-27646 | 3716223 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3778295-17525 | 3778295 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3780291-25137 | 3780291 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3794351-17672 | 3794351 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3839910-31733 | 3839910 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 134020 last 134020 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | tt_setup_repair | 4.5 | repair_TNS best 2082.14 last 2082.14 rows 188 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-2658749 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3500987 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3494893 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-3528635 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3526323 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line -0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5475/5475 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-752037 | col_h9_r2__t1 | 5_2_route | 8.6 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-1394743 | kv3_hg_v1p2 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-632578 | kv3_hgi_v1 | 5_1_grt | 8.6 | last meaningful line 1.2 h ago (302/1311 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4192/4192 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 19.9 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-3959778 | kv3_hub_Wi | 3_3_place_gp | 2.3 | last meaningful line 0.2 h ago (526/526 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3762192 | kv3_pc | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-1788222 | kv3_pc_v1 | 3_5_place_dp | 3.4 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7e-1944787 | kv3_pv_v7e | 3_3_place_gp | 1.1 | overflow best 0.1979 last 0.1979 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | pregrt_ff_hold | 4.4 | repair_Violations best 35505 last 35505 rows 3 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2597592 | sle_st_a_v2 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 8.5 | drt_violations best 109865 last 109865 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-2104875 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 3.2 | last meaningful line 0.1 h ago (512/512 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | eco2-base-3687325 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2733618-26113 | 2733618 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3852226-4492 | 3852226 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3857653-15160 | 3857653 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3875045-29141 | 3875045 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3902390-9897 | 3902390 | route | 0.0 | last meaningful line 0.0 h ago (698/698 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | rdsgn-dsdv-sta | rdsgn-dsdv-sta | rd | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3735756_pg_12256 | so_3735756_pg_12256 | pg_check | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00__cl1b5a6458-2519876 | cbf_q00 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6541/6541 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2671199 | cbf_q00_s2 | 5_1_grt | 6.2 | last meaningful line 1.5 h ago (272/1280 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-1512410 | cbf_q01_s2 | 5_2_route | 9.0 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 11.1 | last meaningful line 0.8 h ago (1290/1291 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | pregrt_ff_hold | 8.8 | repair_TNS best 14039.7 last 14039.7 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 0.8 h ago (73/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 0.5 h ago (73/78 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 0.8 h ago (73/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.8 | repair_TNS best 16715.1 last 16715.1 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.9 | repair_TNS best 5805.94 last 5805.94 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | tt_setup_measure | 6.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | tt_setup_repair | 3.1 | repair_TNS best 1436.94 last 1436.94 rows 92 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 0.5 h ago (73/83 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | tt_setup_repair | 6.3 | repair_TNS best 1351.93 last 1351.93 rows 218 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair | 8.9 | repair_TNS best 2648 last 2648 rows 235 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 7.8 | last meaningful line 1.8 h ago (281/1289 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | pregrt_ff_hold | 6.1 | repair_TNS best 28677 last 28677 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2445878 | ot_s81sl_leaf__t75 | 5_1_grt | 10.6 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t75-2970711 | ot_s81sl_leaf__t75 | 5_1_grt | 10.3 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | pregrt_ff_hold | 8.8 | repair_TNS best 249877 last 249877 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | pregrt_ff_hold | 7.6 | repair_TNS best 10812.8 last 10812.8 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_1_grt | 8.7 | last meaningful line 0.5 h ago (1305/2012 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_1_grt | 7.5 | last meaningful line 0.1 h ago (1004/1010 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 6.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 65.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-v1-583414 | eco2-v1 | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | eco2-v2-567256 | eco2-v2 | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | eco2-v3-593634 | eco2-v3 | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | otc-2691352-925 | 2691352 | otrun | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | otc-2691357-5787 | 2691357 | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | otc-3748585-10130 | 3748585 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | otc-526251-12831 | 526251 | signoff | 4.9 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 242536 last 242536 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl23f6a148-3850368 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-1708331-11539 | 1708331 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | wonderful_curie | wonderful_curie | make | 0.6 | last meaningful line 0.0 h ago (811/811 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_1_grt | 12.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_1_grt | 5.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_1_grt | 5.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 7.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 43.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | pregrt_ff_hold | 7.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 13.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 12.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 5.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | 5_2_route | 12.5 | drt_violations best 2746 last 2746 rows 4 | before-window best 169172, window best 2746 | PROGRESS: drt_violations improved 98.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 37.0 | drt_violations best 85 last 85 rows 40 | before-window best 2241, window best 85 | PROGRESS: drt_violations improved 96.2 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-3086987 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | tt_setup_repair | 10.9 | repair_Violations best 0 last 0 rows 38 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 10.6 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 56.1 | drt_violations best 4 last 4 rows 56 | before-window best 177, window best 4 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 13.8 | drt_violations best 1146 last 1146 rows 16 | before-window best 5978, window best 1146 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_1_grt | 6.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 27.6 | drt_violations best 6280 last 6280 rows 23 | before-window best 6520, window best 6280 | PROGRESS: drt_violations improved 3.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | 5_2_route | 13.2 | drt_violations best 94542 last 94542 rows 5 | before-window best 145095, window best 94542 | PROGRESS: drt_violations improved 34.8 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 39.9 | drt_violations best 161824 last 161824 rows 6 | before-window best 182063, window best 161824 | PROGRESS: drt_violations improved 11.1 % in window |  |

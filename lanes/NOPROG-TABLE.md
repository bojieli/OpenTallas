# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'NO-PROGRESS': 5, 'GRT-LABEL': 7, 'YOUNG': 35, 'NO-DATA': 9, 'KEEP': 3, 'EXCLUDED': 1, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-838520 | hd_lep0N_h | 4_2_tapbal_grt | 3.3 | last meaningful line 2.3 h ago (56/59 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -669.57 ps (< -300, gate TT >= -42); job age 3.3 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 87.3 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 31.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | tt_setup_repair_grt | 30.4 | repair_Violations best 4482 last 4482 rows 64 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -809.41 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 77.4 | last meaningful line 14.6 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 14.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 80.9 | last meaningful line 66.8 h ago (281/1379 lines) | NO-PROGRESS: no new non-iteration log line for 66.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 80.9 | last meaningful line 66.0 h ago (282/1369 lines) | NO-PROGRESS: no new non-iteration log line for 66.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-kit-1534553 | kit | 5_1_grt | 6.0 | grt rounds 2 overflow 5:19364 -> 10:14871 | GRT-LABEL: DESIGN-FAIL: overflow 14871 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:45706 -> 10:35310 | GRT-LABEL: DESIGN-FAIL: overflow 35310 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:45978 -> 10:35185 | GRT-LABEL: DESIGN-FAIL: overflow 35185 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 20.3 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 39.6 | grt rounds 2 overflow 5:51776 -> 10:49083 | GRT-LABEL: DESIGN-FAIL: overflow 49083 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 24.8 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_2_route | 4.9 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | hat_gate_before_TT | 4.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_2_route | 4.4 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 5_2_route | 5.6 | drt_violations best 566 last 566 rows 4 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | 5_3_fillcell | 4.9 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 5_1_grt | 6.4 | last meaningful line 0.3 h ago (329/1531 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | postcts_gate_FF | 43.3 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_2_route | 9.4 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | abstract_exact | 7.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_2_route | 9.9 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_2_route | 4.7 | drt_violations best 73430 last 73430 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-453632-21717 | 453632 | merged_9 | 0.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_2_route | 27.8 | drt_violations best 125976 last 125976 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_2_route | 21.0 | last meaningful line 0.2 h ago (322/323 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_289709_pg_17120 | so_289709_pg_17120 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 20.3 | drt_violations best 77491 last 77491 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | tt_setup_measure_grt | 6.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | hat_gate_after_FF | 30.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | mdrcproof-BASE-36499 | mdrcproof-BASE | route_arm | 1.3 | last meaningful line 0.0 h ago (1298/1298 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIX-36595 | mdrcproof-FIX | route_arm | 1.3 | last meaningful line 0.0 h ago (1298/1298 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXPRL-591178 | mdrcproof-FIXPRL | route_arm | 1.0 | last meaningful line 0.1 h ago (1248/1248 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | mdrcproof-FIXRT-591733 | mdrcproof-FIXRT | route_arm | 1.0 | last meaningful line 0.1 h ago (1248/1248 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 19.4 | drt_violations best 130110 last 130110 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-2501645 | slw_su_l1 | postcts_gate_TT | 1.9 | last meaningful line 0.0 h ago (956/956 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 5.7 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 33.9 | last meaningful line 0.5 h ago (1309/1310 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | hat_gate_after_TT | 24.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1381397 | sle_fw_v2 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (5851/5851 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | postcts_gate_FF | 15.8 | last meaningful line 0.2 h ago (777/777 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 12.9 | repair_TNS best 54280.4 last 54280.4 rows 7 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | abstract_exact | 24.8 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 18.8 | drt_violations best 199274 last 199274 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 3.3 | last meaningful line 3.3 h ago (2/2 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 20.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 6.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 38.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 24.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 13.7 | grt_hold_TNS best 583398 last 583398 rows 23 | before-window best 1.4166e+06, window best 583398 | PROGRESS: grt_hold_TNS improved 58.8 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 44.3 | drt_violations best 74 last 74 rows 44 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 26.6 | drt_violations best 5 last 5 rows 49 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 31.0 | drt_violations best 6148 last 6148 rows 20 | before-window best 10565, window best 6148 | PROGRESS: drt_violations improved 41.8 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 31.0 | drt_violations best 6148 last 6148 rows 20 | before-window best 9173, window best 6148 | PROGRESS: drt_violations improved 33.0 % in window |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 31.3 | drt_violations best 296 last 417 rows 29 | before-window best 313285, window best 296 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 31.2 | drt_violations best 6337 last 11684 rows 18 | before-window best 17499, window best 6337 | PROGRESS: drt_violations improved 63.8 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 28.5 | drt_violations best 2144 last 2430 rows 24 | before-window best 3181, window best 2144 | PROGRESS: drt_violations improved 32.6 % in window |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 7.4 | repair_TNS best 174040 last 174040 rows 72 | before-window best 236173, window best 174040 | PROGRESS: repair_TNS improved 26.3 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 39.6 | repair_TNS best 279.665 last 279.665 rows 16 | before-window best 398.554, window best 279.665 | PROGRESS: repair_TNS improved 29.8 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 31.3 | drt_violations best 898 last 898 rows 15 | before-window best 319971, window best 898 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 28.2 | drt_violations best 7161 last 7161 rows 15 | before-window best 23509, window best 7161 | PROGRESS: drt_violations improved 69.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 28.2 | drt_violations best 6224 last 6224 rows 17 | before-window best 18464, window best 6224 | PROGRESS: drt_violations improved 66.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 13.2 | drt_violations best 8362 last 8362 rows 14 | before-window best 25869, window best 8362 | PROGRESS: drt_violations improved 67.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 30.7 | drt_violations best 6923 last 6923 rows 16 | before-window best 17836, window best 6923 | PROGRESS: drt_violations improved 61.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 30.6 | drt_violations best 6923 last 6923 rows 16 | before-window best 18562, window best 6923 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 37.7 | drt_violations best 47 last 47 rows 51 | before-window best 1538, window best 47 | PROGRESS: drt_violations improved 96.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 31.4 | drt_violations best 5577 last 5577 rows 22 | before-window best 10481, window best 5577 | PROGRESS: drt_violations improved 46.8 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 25.0 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 33.9 | drt_violations best 2 last 2 rows 42 | before-window best 123684, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 33.9 | drt_violations best 1 last 1 rows 50 | before-window best 295045, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 39.5 | drt_violations best 112163 last 112163 rows 7 | before-window best 125045, window best 112163 | PROGRESS: drt_violations improved 10.3 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 18.6 | drt_violations best 23 last 23 rows 44 | before-window best 25838, window best 23 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 36.5 | drt_violations best 6337 last 6993 rows 19 | before-window best 8168, window best 6337 | PROGRESS: drt_violations improved 22.4 % in window |  |

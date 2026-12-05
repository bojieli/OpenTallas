# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 8, 'YOUNG': 44, 'NO-DATA': 14, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 5_1_grt | 3.6 | grt rounds 2 overflow 5:16795 -> 10:10668 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -880.86 ps (< -300, gate TT >= -42); job age 3. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 41.6 | last meaningful line 21.8 h ago (287/1375 lines) | NO-PROGRESS: no new non-iteration log line for 21.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 85.5 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 29.4 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 75.7 | last meaningful line 12.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 12.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 79.2 | last meaningful line 65.4 h ago (281/1378 lines) | NO-PROGRESS: no new non-iteration log line for 65.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 79.1 | last meaningful line 64.6 h ago (282/1368 lines) | NO-PROGRESS: no new non-iteration log line for 64.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:6551 -> 10:3437 | GRT-LABEL: DESIGN-FAIL: overflow 3437 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-3917984 | kit | 5_1_grt | 4.7 | grt rounds 2 overflow 5:101520 -> 10:53736 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 18.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 28.6 | grt rounds 2 overflow 5:14064 -> 10:11756 | GRT-LABEL: DESIGN-FAIL: overflow 11756 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 28.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 22.8 | grt rounds 2 overflow 5:47975 -> 10:43292 | GRT-LABEL: DESIGN-FAIL: overflow 43292 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 37.9 | grt rounds 2 overflow 5:51776 -> 10:49083 | GRT-LABEL: DESIGN-FAIL: overflow 49083 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 23.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (1103/1103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1320/1885 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (283/1293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | 5_2_route | 3.2 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-3609208 | hd_lep0N_h | 4_2_tapbal_grt | 3.0 | last meaningful line 1.8 h ago (56/58 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-838520 | hd_lep0N_h | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (56/57 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | postcts_gate_TT | 4.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | tt_setup_repair_grt | 4.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | pregrt_ff_hold | 4.6 | repair_TNS best 334584 last 334584 rows 246 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | postcts_gate_FF | 7.6 | last meaningful line 0.1 h ago (111525/111525 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_2_route | 5.6 | drt_violations best 1870 last 1870 rows 5 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | postcts_gate_FF | 8.2 | last meaningful line 0.1 h ago (126805/126805 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 12.0 | repair_TNS best 680189 last 680189 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | postcts_gate_FF | 2.9 | last meaningful line -0.0 h ago (31069/31069 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-3028333 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3102227-36 | 3102227 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3157300-9844 | 3157300 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3167166-29528 | 3167166 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-582224 | cbx_q10 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | postcts_gate_FF | 26.1 | last meaningful line 0.0 h ago (922/922 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-1124807 | ot_s81sl_leaf__t46 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | postcts_gate_TT | 19.3 | last meaningful line 0.3 h ago (55/55 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 5.7 | repair_TNS best 199975 last 199975 rows 42 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | so_2932989_pg_27467 | so_2932989_pg_27467 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2947557_pg_85972 | so_2947557_pg_85972 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 37.9 | last meaningful line 4.5 h ago (1296/2346 lines) | YOUNG: evidence 5.1 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 18.5 | drt_violations best 274404 last 274404 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | postcts_gate_TT | 4.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (318/1325 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (318/1325 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | nprep-3349645-grt-TT | nprep-3349645-grt-TT | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1972/1987 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 26.4 | drt_violations best 25012 last 25012 rows 3 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 17.7 | drt_violations best 395117 last 395117 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-2577513 | kit | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_l1__cla2a78701-2501645 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5465/5465 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 3.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 5_1_grt | 2.9 | last meaningful line 0.5 h ago (272/1277 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 32.1 | last meaningful line 0.2 h ago (1299/1300 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 32.2 | drt_violations best 20378 last 20378 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 22.6 | drt_violations best 8256 last 8256 rows 4 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1381397 | sle_fw_v2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | postcts_gate_TT | 14.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-668377-8473 | 668377 | signoff | 2.1 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | so_2257549_pg_62708 | so_2257549_pg_62708 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 11.2 | repair_TNS best 74623.4 last 74623.4 rows 3 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | abstract_exact | 23.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 17.0 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 1.6 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | eco2-base-2261858 | eco2-base | signoff | 0.9 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 19.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 4.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 37.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 22.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | pregrt_ff_hold | 3.2 | repair_TNS best 0 last 0 rows 244 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 42.6 | drt_violations best 74 last 74 rows 44 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 24.9 | drt_violations best 5 last 5 rows 46 | before-window best 11, window best 5 | PROGRESS: drt_violations improved 54.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 29.3 | drt_violations best 6337 last 11684 rows 18 | before-window best 15209, window best 6337 | PROGRESS: drt_violations improved 58.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 29.3 | drt_violations best 6337 last 11684 rows 18 | before-window best 15209, window best 6337 | PROGRESS: drt_violations improved 58.3 % in window |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 29.6 | drt_violations best 908 last 908 rows 15 | before-window best 313285, window best 908 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 29.4 | drt_violations best 6777 last 6777 rows 16 | before-window best 23486, window best 6777 | PROGRESS: drt_violations improved 71.1 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 26.8 | drt_violations best 2144 last 2430 rows 23 | before-window best 5404, window best 2144 | PROGRESS: drt_violations improved 60.3 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 37.9 | grt_hold_TNS best 1214.2 last 1214.2 rows 13 | before-window best 15362.7, window best 1214.2 | PROGRESS: grt_hold_TNS improved 92.1 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 29.6 | drt_violations best 7037 last 7037 rows 6 | before-window best 319971, window best 7037 | PROGRESS: drt_violations improved 97.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 26.4 | drt_violations best 8837 last 8837 rows 13 | before-window best 188235, window best 8837 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 26.4 | drt_violations best 8145 last 8145 rows 14 | before-window best 62984, window best 8145 | PROGRESS: drt_violations improved 87.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 11.4 | drt_violations best 11041 last 11041 rows 12 | before-window best 209909, window best 11041 | PROGRESS: drt_violations improved 94.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 29.0 | drt_violations best 8949 last 8949 rows 14 | before-window best 45851, window best 8949 | PROGRESS: drt_violations improved 80.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 28.9 | drt_violations best 8949 last 8949 rows 14 | before-window best 45851, window best 8949 | PROGRESS: drt_violations improved 80.5 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 35.9 | drt_violations best 47 last 47 rows 47 | before-window best 45017, window best 47 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 29.6 | drt_violations best 6223 last 10233 rows 18 | before-window best 16700, window best 6223 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 23.3 | drt_violations best 6 last 6 rows 40 | before-window best 46, window best 6 | PROGRESS: drt_violations improved 87.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 32.2 | drt_violations best 78 last 78 rows 15 | before-window best 295045, window best 78 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 37.8 | drt_violations best 114145 last 114145 rows 6 | before-window best 159184, window best 114145 | PROGRESS: drt_violations improved 28.3 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 16.8 | drt_violations best 28 last 28 rows 39 | before-window best 130214, window best 28 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 34.8 | drt_violations best 6337 last 11684 rows 18 | before-window best 10565, window best 6337 | PROGRESS: drt_violations improved 40.0 % in window |  |

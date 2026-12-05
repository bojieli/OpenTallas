# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 23:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 9, 'YOUNG': 49, 'NO-DATA': 17, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 23}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 40.8 | last meaningful line 21.2 h ago (287/1374 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 84.8 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 28.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | tt_setup_repair_grt | 10.8 | repair_Violations best 4348 last 4396 rows 87 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -338.52 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 74.9 | last meaningful line 12.1 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 12.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 78.4 | last meaningful line 64.8 h ago (281/1378 lines) | NO-PROGRESS: no new non-iteration log line for 64.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 78.4 | last meaningful line 64.0 h ago (282/1368 lines) | NO-PROGRESS: no new non-iteration log line for 64.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-kit-1534553 | kit | 5_1_grt | 3.5 | grt rounds 2 overflow 5:55270 -> 10:14024 | GRT-LABEL: DESIGN-FAIL: overflow 14024 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-3917984 | kit | 5_1_grt | 4.0 | grt rounds 2 overflow 5:101520 -> 10:53736 | GRT-LABEL: DESIGN-FAIL: overflow 53736 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 17.8 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 27.8 | grt rounds 2 overflow 5:14064 -> 10:11756 | GRT-LABEL: DESIGN-FAIL: overflow 11756 at round 10 > 1000 |  |
| epyc9 | dpkit-kit-2450763 | kit | 5_1_grt | 4.0 | grt rounds 2 overflow 5:8359 -> 10:4279 | GRT-LABEL: DESIGN-FAIL: overflow 4279 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 27.9 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 22.1 | grt rounds 2 overflow 5:47975 -> 10:43292 | GRT-LABEL: DESIGN-FAIL: overflow 43292 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 37.1 | grt rounds 2 overflow 5:51776 -> 10:49083 | GRT-LABEL: DESIGN-FAIL: overflow 49083 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 22.3 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | tt_setup_repair_grt | 2.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | pregrt_ff_hold | 2.4 | repair_TNS best 86156.5 last 86156.5 rows 157 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (1922/1972 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-3375248 | cbx_q10 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (838/844 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (266/1272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-3609208 | hd_lep0N_h | 4_2_tapbal_grt | 2.2 | last meaningful line 1.0 h ago (56/58 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-838520 | hd_lep0N_h | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8178/8179 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (283/1287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (9659/9659 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | postcts_gate_TT | 6.9 | last meaningful line 0.2 h ago (111523/111523 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_2_route | 4.9 | drt_violations best 71404 last 71404 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | postcts_gate_TT | 7.4 | last meaningful line 0.1 h ago (126811/126811 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 11.2 | repair_TNS best 757662 last 757662 rows 7 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | hat_gate_after_TT | 2.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_su_l1__cl5ea486db-2062393 | sle_su_l1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3894/3894 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-base-873027 | eco2-base | signoff | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1146910-16889 | 1146910 | shorts | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-1160515-27252 | 1160515 | shorts | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-1392629-29929 | 1392629 | merged_3 | 0.9 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2407804-32516 | 2407804 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2407805-14751 | 2407805 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl89936551-582224 | cbx_q10 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 25.3 | last meaningful line 0.0 h ago (2342/2342 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 28.8 | drt_violations best 5140 last 5140 rows 10 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-1124807 | ot_s81sl_leaf__t46 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | postcts_gate_TT | 18.5 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-kit_sl70_-1899695 | kvcore-kit_sl70_ | 6_report | 0.4 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 4.9 | repair_TNS best 212029 last 212029 rows 28 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | so_1611553_pg_21885 | so_1611553_pg_21885 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 37.1 | last meaningful line 3.8 h ago (1296/2341 lines) | YOUNG: evidence 4.3 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 17.8 | last meaningful line 0.2 h ago (1301/1302 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 28.8 | drt_violations best 63836 last 63836 rows 3 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1320/1885 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | pregrt_ff_hold | 4.0 | repair_TNS best 26354.3 last 26354.3 rows 440 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | np-1260963 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | nprep-2074764-grt-FF | nprep-2074764-grt-FF | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | hat_gate_before_TT | 2.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 25.7 | drt_violations best 187277 last 187277 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 16.9 | drt_violations best 395117 last 395117 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kit-2577513 | kit | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (271/1280 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 3.2 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 31.4 | last meaningful line 0.5 h ago (1293/1294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 31.4 | drt_violations best 123684 last 123684 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 26119 last 26119 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-kit-2261153 | kit | postcts_gate_TT | 3.9 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1381397 | sle_fw_v2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 13.3 | last meaningful line 0.2 h ago (1518/1568 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | ot-rb-2257549-0-digest | ot-rb-2257549-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | otc-668377-8473 | 668377 | signoff | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | so_214775_ff_12226 | so_214775_ff_12226 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel1 | so_214775_tt_12226 | so_214775_tt_12226 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | 5_1_grt | 10.4 | last meaningful line 0.5 h ago (1287/2297 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_3_fillcell | 22.3 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 16.3 | last meaningful line 0.3 h ago (297/298 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | eco2-base-157438 | eco2-base | signoff | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | eco2-base-2261858 | eco2-base | signoff | 0.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 18.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 3.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 36.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 22.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_1_grt | 3.1 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 41.8 | drt_violations best 74 last 74 rows 44 | before-window best 94, window best 74 | PROGRESS: drt_violations improved 21.3 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 24.1 | drt_violations best 5 last 5 rows 44 | before-window best 11, window best 5 | PROGRESS: drt_violations improved 54.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 28.5 | drt_violations best 6337 last 11684 rows 18 | before-window best 16899, window best 6337 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 28.5 | drt_violations best 6337 last 11684 rows 18 | before-window best 16899, window best 6337 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 28.7 | drt_violations best 7454 last 7454 rows 15 | before-window best 46483, window best 7454 | PROGRESS: drt_violations improved 84.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 26.0 | drt_violations best 2144 last 2807 rows 21 | before-window best 6780, window best 2144 | PROGRESS: drt_violations improved 68.4 % in window |  |
| epyc7 | kvcore-kv3_hgland_w__112.32x1520.64_-2123045 | kvcore-kv3_hgland_w__112.32x1520.64_ | 5_2_route | 0.1 | drt_violations best 0 last 0 rows 4 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 37.1 | repair_TNS best 2013.3 last 2013.3 rows 18 | before-window best 2681.62, window best 2013.3 | PROGRESS: repair_TNS improved 24.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 25.7 | drt_violations best 10277 last 10277 rows 12 | before-window best 188235, window best 10277 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 25.7 | drt_violations best 8837 last 8837 rows 13 | before-window best 188235, window best 8837 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 10.7 | drt_violations best 16400 last 16400 rows 10 | before-window best 209909, window best 16400 | PROGRESS: drt_violations improved 92.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 28.2 | drt_violations best 9729 last 9729 rows 13 | before-window best 186938, window best 9729 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 28.1 | drt_violations best 9729 last 9729 rows 13 | before-window best 186938, window best 9729 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc8 | dpkit-kit-3907666 | kit | 5_1_grt | 4.0 | grt_overflow best 0 last 575 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 35.2 | drt_violations best 48 last 48 rows 44 | before-window best 179018, window best 48 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 28.9 | drt_violations best 6223 last 10233 rows 18 | before-window best 17316, window best 6223 | PROGRESS: drt_violations improved 64.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 28.9 | drt_violations best 5341 last 5341 rows 27 | before-window best 10500, window best 5341 | PROGRESS: drt_violations improved 49.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 22.5 | drt_violations best 10 last 10 rows 32 | before-window best 54, window best 10 | PROGRESS: drt_violations improved 81.5 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 31.4 | drt_violations best 1875 last 1875 rows 8 | before-window best 295045, window best 1875 | PROGRESS: drt_violations improved 99.4 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 37.0 | drt_violations best 114145 last 114145 rows 6 | before-window best 159184, window best 114145 | PROGRESS: drt_violations improved 28.3 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 16.1 | drt_violations best 47 last 47 rows 31 | before-window best 130214, window best 47 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 34.0 | drt_violations best 6337 last 11684 rows 18 | before-window best 12869, window best 6337 | PROGRESS: drt_violations improved 50.8 % in window |  |

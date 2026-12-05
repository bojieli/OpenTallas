# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 22:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 11, 'YOUNG': 61, 'NO-DATA': 15, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 26}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 39.8 | last meaningful line 20.0 h ago (287/1372 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 83.8 | drt_violations best 5 last 5 rows 49 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 27.6 | repair_Violations best 3121 last 3134 rows 151 | before-window best 3121, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORT-ONLY: lane-own kit (KV-PUB-R4 decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 73.9 | last meaningful line 11.1 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 11.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 77.4 | last meaningful line 64.0 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 64.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 77.4 | last meaningful line 63.2 h ago (282/1367 lines) | NO-PROGRESS: no new non-iteration log line for 63.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 17.5 | grt rounds 2 overflow 5:22785 -> 10:17856 | GRT-LABEL: DESIGN-FAIL: overflow 17856 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 16.8 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 9.8 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 26.8 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kit-2450763 | kit | 5_1_grt | 3.0 | grt rounds 2 overflow 5:13545 -> 10:5613 | GRT-LABEL: DESIGN-FAIL: overflow 5613 at round 10 > 1000 |  |
| epyc9 | dpkit-kit-2577513 | kit | 5_1_grt | 2.9 | grt rounds 2 overflow 5:21569 -> 10:2168 | GRT-LABEL: DESIGN-FAIL: overflow 2168 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 26.9 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kit-2261153 | kit | 5_1_grt | 2.9 | grt rounds 2 overflow 5:6551 -> 10:3437 | GRT-LABEL: DESIGN-FAIL: overflow 3437 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 21.1 | grt rounds 2 overflow 5:47975 -> 10:43292 | GRT-LABEL: DESIGN-FAIL: overflow 43292 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 36.1 | grt rounds 2 overflow 5:51776 -> 10:49083 | GRT-LABEL: DESIGN-FAIL: overflow 49083 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 21.3 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (1902/1917 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01_s2-3473143 | cbf_q01_s2 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3378970 | cbn_q01 | tt_setup_repair | 1.4 | repair_TNS best 252286 last 252286 rows 551 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3917648 | cbn_q11 | tt_setup_measure | 0.9 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | tt_setup_repair_grt | 2.1 | repair_Remaining best 13993 last 13993 rows 250 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-3374626 | cbx_q10 | tt_setup_repair_grt | 1.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-3375248 | cbx_q10 | 5_1_grt | 1.4 | repair_Remaining best 203991 last 203991 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 5_1_grt | 1.8 | last meaningful line 0.7 h ago (266/1276 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-342627 | hd_lep0N_h | 3_3_place_gp | 0.3 | overflow best 0.2969 last 0.2969 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-3609208 | hd_lep0N_h | 4_2_tapbal_grt | 1.2 | last meaningful line 0.1 h ago (56/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1501243 | kit | hat_gate_after_FF | 2.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1319/1936 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kit-1523025 | kit | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | pregrt_ff_hold | 2.5 | repair_Violations best 414 last 446 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (9254/9254 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | hat_gate_after_FF | 5.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_2_route | 3.9 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | hat_gate_after_TT | 6.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 10.2 | repair_TNS best 880651 last 880651 rows 15 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3639555 | slw_st_a_v1 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (1308/2004 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2960193 | np | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 29.7 | drt_violations best 119924 last 119924 rows 3 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | eco2-base-873027 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1146910-16889 | 1146910 | deck_pin | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1160515-27252 | 1160515 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-1278587-18815 | 1278587 | drc_B.otrun | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_3 | tiles_tiles_r23_T_t10_3 | drt | 0.1 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_3 | tiles_tiles_r23_T_t11_3 | drt | 0.1 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_4 | tiles_tiles_r23_T_t12_4 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_2 | tiles_tiles_r23_T_t18_2 | drt | 0.4 | last meaningful line 0.0 h ago (714/714 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_3 | tiles_tiles_r23_T_t18_3 | drt | 0.1 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_2 | tiles_tiles_r23_T_t1_2 | drt | 0.4 | last meaningful line 0.0 h ago (555/555 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t6_20 | tiles_tiles_r23_T_t6_20 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t9_4 | tiles_tiles_r23_T_t9_4 | drt | 0.1 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 3.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbx_q10__cl89936551-582224 | cbx_q10 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5627/5627 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 24.3 | last meaningful line 2.2 h ago (1286/2326 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 27.8 | drt_violations best 17378 last 17378 rows 4 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-1124807 | ot_s81sl_leaf__t46 | postcts_gate_TT | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | abstract_exact | 26.9 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 3.9 | repair_TNS best 228481 last 228481 rows 10 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | so_1208839_pg_91456 | so_1208839_pg_91456 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 36.1 | last meaningful line 2.8 h ago (1296/2334 lines) | YOUNG: evidence 3.3 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_2_route | 16.8 | last meaningful line 0.1 h ago (1289/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 27.8 | drt_violations best 93867 last 93867 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-516938 | col_h9_r1__t1 | postcts_gate_FF | 2.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (274/1278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (1975/1992 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | tt_setup_repair | 3.0 | repair_TNS best 226774 last 226774 rows 913 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kit-4035194 | kit | hat_gate_before_FF | 2.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188044 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 0.3 | repair_Violations best 11395 last 11395 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-188124 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 0.3 | repair_Violations best 12097 last 12097 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | np-1260963 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1261904 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (288/1296 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 24.7 | drt_violations best 187277 last 187277 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_2_route | 15.9 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair_grt | 25.4 | repair_Violations best 16 last 16 rows 99 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | np-3340477 | np | - | 2.2 |  | NO-DATA: no log found |  |
| intel1 | dpkit-cbf_q00_s2-4008479 | cbf_q00_s2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6465/6465 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_2_route | 30.4 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 30.4 | drt_violations best 123684 last 123684 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | abstract_exact | 36.2 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 20.8 | drt_violations best 105585 last 105585 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 12.3 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | eco2-base-3048243 | eco2-base | signoff | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | otc-668377-8473 | 668377 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_2_route | 15.3 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_3444939_ff_20691 | so_3444939_ff_20691 | signoff | 0.7 |  | NO-DATA: empty log |  |
| intel2 | so_3444939_tt_20691 | so_3444939_tt_20691 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 34.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 17.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 2.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 35.3 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 21.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 31.6 | drt_violations best 176 last 177 rows 43 | before-window best 227, window best 176 | PROGRESS: drt_violations improved 22.5 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 40.8 | drt_violations best 94 last 94 rows 43 | before-window best 94, window best 94 | PROGRESS: drt_violations: active iteration at 82 < best completed total 94 (in-iteration D |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 23.1 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 6777 last 6777 rows 16 | before-window best 17997, window best 6777 | PROGRESS: drt_violations improved 62.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 6777 last 6777 rows 16 | before-window best 17997, window best 6777 | PROGRESS: drt_violations improved 62.3 % in window |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 27.4 | drt_violations best 4607 last 4607 rows 13 | before-window best 281423, window best 4607 | PROGRESS: drt_violations improved 98.4 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 27.7 | drt_violations best 9173 last 9173 rows 13 | before-window best 189376, window best 9173 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 25.0 | drt_violations best 2144 last 2983 rows 20 | before-window best 8909, window best 2144 | PROGRESS: drt_violations improved 75.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 36.1 | repair_TNS best 3587.05 last 3587.05 rows 4 | before-window best 3725.12, window best 3587.05 | PROGRESS: repair_TNS improved 3.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 24.7 | drt_violations best 14855 last 14855 rows 10 | before-window best 188235, window best 14855 | PROGRESS: drt_violations improved 92.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 24.7 | drt_violations best 12297 last 12297 rows 11 | before-window best 188235, window best 12297 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 9.7 | drt_violations best 17217 last 17217 rows 9 | before-window best 209909, window best 17217 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 27.2 | drt_violations best 10481 last 10481 rows 12 | before-window best 186938, window best 10481 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 27.1 | drt_violations best 12819 last 12819 rows 11 | before-window best 186938, window best 12819 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc8 | dpkit-kit-3907666 | kit | 5_1_grt | 3.0 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 34.2 | drt_violations best 54 last 54 rows 37 | before-window best 179018, window best 54 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 24.7 | drt_violations best 4685 last 4685 rows 23 | before-window best 19436, window best 4685 | PROGRESS: drt_violations improved 75.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 27.9 | drt_violations best 7507 last 7507 rows 15 | before-window best 20018, window best 7507 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 27.9 | drt_violations best 6224 last 6224 rows 21 | before-window best 12072, window best 6224 | PROGRESS: drt_violations improved 48.4 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 21.5 | drt_violations best 11 last 11 rows 30 | before-window best 228, window best 11 | PROGRESS: drt_violations improved 95.2 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 30.4 | drt_violations best 52163 last 52163 rows 3 | before-window best 295045, window best 52163 | PROGRESS: drt_violations improved 82.3 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 36.0 | drt_violations best 118653 last 118653 rows 5 | before-window best 159184, window best 118653 | PROGRESS: drt_violations improved 25.5 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 15.1 | drt_violations best 111 last 111 rows 23 | before-window best 130214, window best 111 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.4 | last meaningful line 0.0 h ago (126/126 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 33.0 | drt_violations best 6777 last 6777 rows 16 | before-window best 12869, window best 6777 | PROGRESS: drt_violations improved 47.3 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 21.3 | drt_violations best 115 last 115 rows 22 | before-window best 21920, window best 115 | PROGRESS: drt_violations improved 99.5 % in window |  |

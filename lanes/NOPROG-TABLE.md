# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 5, 'YOUNG': 77, 'NO-DATA': 39, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 38.1 | last meaningful line 18.2 h ago (287/1369 lines) | NO-PROGRESS: no new non-iteration log line for 18.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:47057 -> 10:46786 | UNSIGNABLE: GRT overflow flat: overflow 47057 at iteration 5 -> 46786 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 82.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 25.9 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 72.2 | last meaningful line 9.4 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 9.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 75.7 | last meaningful line 62.6 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 62.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 75.6 | last meaningful line 61.8 h ago (282/1367 lines) | NO-PROGRESS: no new non-iteration log line for 61.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 15.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 8.1 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 25.1 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 25.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 19.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6645/6645 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2738372 | cbn_q11 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4697/4697 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 4_1_cts | 0.1 | repair_Viol best 2839 last 2839 rows 59 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_h-2931283 | hd_lep0N_h | 3_2_place_iop | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1501243 | kit | tt_setup_repair | 1.2 | repair_TNS best 120173 last 120173 rows 286 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1523025 | kit | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6072/6072 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6872/6873 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kit-1542293 | kit | 3_3_place_gp | 0.9 | overflow best 0.2171 last 0.4251 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kit-1579650 | kit | 3_3_place_gp | 0.8 | overflow best 0.2113 last 0.2113 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1601420 | kit | 3_3_place_gp | 0.7 | overflow best 0.0999 last 0.0999 rows 48 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (1996/2013 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (2148/2165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_1_grt | 4.7 | last meaningful line 0.1 h ago (2072/2089 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 8.5 | repair_TNS best 1.23515e+06 last 1.23515e+06 rows 18 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-2843277 | slw_st_a_v1 | 3_3_place_gp | 0.2 | overflow best 0.3306 last 0.3306 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | np-2570985 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2842743 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2856960 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | np-2858753 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | np-2864204 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | np-2960193 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | np-rep-2729058 | np-rep | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | np-rep-2843033 | np-rep | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | np-rep-2999504 | np-rep | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 28.0 | drt_violations best 472394 last 472394 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 6_report | 8.6 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | np-2800025 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2024038-8813 | 2024038 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2351278-22340 | 2351278 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2374014-19533 | 2374014 | deck_pin | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2401675-28099 | 2401675 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2404555-3830 | 2404555 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2535094-18992 | 2535094 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2537060-1034 | 2537060 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2698347-5215 | 2698347 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2779860-1429 | 2779860 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2798661-17109 | 2798661 | parent | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2987492-27263 | 2987492 | deck_pin | 0.3 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | np-2169757 | np | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | otc-2551580-11706 | 2551580 | drt_D | 0.7 | last meaningful line 0.1 h ago (1282/1282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_13 | tiles_tiles_r23_T_t10_13 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_3 | tiles_tiles_r23_T_t17_3 | drt | 0.3 | last meaningful line 0.0 h ago (603/603 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_20 | tiles_tiles_r23_T_t22_20 | drt | 0.1 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_20 | tiles_tiles_r23_T_t28_20 | drt | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_2 | tiles_tiles_r23_T_t2_2 | drt | 0.2 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_20 | tiles_tiles_r23_T_t3_20 | drt | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_13 | tiles_tiles_r23_T_t4_13 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_13 | tiles_tiles_r23_T_t5_13 | drt | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 22.6 | last meaningful line 0.5 h ago (1286/2297 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 25.6 | drt_violations best 21489 last 21489 rows 4 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 26.1 | drt_violations best 313285 last 313285 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | 5_2_route | 2.6 | drt_violations best 1110 last 1376 rows 36 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_3_fillcell | 25.2 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | hat_gate_before_FF | 15.8 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgland_e__129.6x1520.64_-1256335 | kvcore-kv3_hgland_e__129.6x1520.64_ | 6_report | 0.7 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 2.2 | repair_Viol best 238 last 238 rows 260 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | kvcore-route_-961224 | kvcore-route_ | 5_1_grt | 1.0 | repair_Viol best 1491 last 1491 rows 152 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | np-1803104 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_2_route | 2.3 | drt_violations best 753 last 753 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_1870076_pg_31685 | so_1870076_pg_31685 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 34.4 | last meaningful line 1.0 h ago (1296/2319 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 15.0 | repair_Remaining best 27874 last 27874 rows 286 | YOUNG: evidence 2.4 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 26.1 | drt_violations best 319971 last 319971 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-516938 | col_h9_r1__t1 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (2326/3358 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 3 last 3 rows 13 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6551/6551 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5856/5856 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-4035194 | kit | tt_setup_repair | 1.2 | repair_TNS best 656700 last 656700 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | eco2-base-1446780 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | np-1260963 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1261904 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | np-1622308 | np | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | np-rep-1606355 | np-rep | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | npkvhg-hooks-3589738 | npkvhg-hooks | tt_setup_repair | 0.2 | repair_Viol best 736 last 736 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | npkvhg-hooks-3589784 | npkvhg-hooks | tt_setup_repair | 0.1 | repair_Viol best 592 last 592 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 22.9 | last meaningful line 0.2 h ago (1295/1296 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | postcts_gate_FF | 14.2 | last meaningful line 0.0 h ago (2571/2571 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-2450763 | kit | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4655/4655 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-2553767 | kit | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-2577513 | kit | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair_grt | 23.6 | repair_Viol best 1029 last 1029 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | np-3339812 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | np-3339949 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | np-3340477 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | np-3551554 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | np-3674878 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tool-hold2-t74b | tool-hold2-t74b | hat_gate_after_FF | 0.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2327134 | cbf_q00_s2 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 28.6 | last meaningful line 2.7 h ago (1292/2323 lines) | YOUNG: evidence 3.5 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 28.7 | last meaningful line 0.3 h ago (1301/1302 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 19.1 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kit-2261153 | kit | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (3923/3923 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 19.3 | last meaningful line 2.5 h ago (318/1328 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 34.4 | last meaningful line 1.0 h ago (312/1319 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | abstract_exact | 22.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 10.1 | drt_violations best 15383 last 15383 rows 4 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 10.6 | last meaningful line 0.3 h ago (183/183 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | eco2-base-3048243 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | eco2-base-3138797 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | np-3344943 | np | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | np-3415491 | np | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.7 | repair_TNS best 181195 last 181195 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | postcts_gate_FF | 13.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | generate_abstract | 15.3 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_561414_pg_49092 | so_561414_pg_49092 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 32.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 15.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 33.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 19.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 27.1 | drt_violations best 5390 last 5390 rows 23 | before-window best 17066, window best 5390 | PROGRESS: drt_violations improved 68.4 % in window |  |
| epyc10 | dpkit-kit-1562439 | kit | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 29.8 | drt_violations best 176 last 177 rows 39 | before-window best 2551, window best 176 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 39.1 | drt_violations best 94 last 94 rows 42 | before-window best 99, window best 94 | PROGRESS: drt_violations improved 5.1 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 21.4 | drt_violations best 6 last 6 rows 43 | before-window best 46, window best 6 | PROGRESS: drt_violations improved 87.0 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 15.4 | drt_violations best 1 last 1 rows 53 | before-window best 2, window best 1 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 25.8 | drt_violations best 9173 last 9173 rows 13 | before-window best 46483, window best 9173 | PROGRESS: drt_violations improved 80.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 25.8 | drt_violations best 8168 last 8168 rows 14 | before-window best 46483, window best 8168 | PROGRESS: drt_violations improved 82.4 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 25.9 | drt_violations best 15209 last 15209 rows 10 | before-window best 189376, window best 15209 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 4579 last 4579 rows 22 | before-window best 20144, window best 4579 | PROGRESS: drt_violations improved 77.3 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 23.3 | drt_violations best 2144 last 11000 rows 18 | before-window best 13894, window best 2144 | PROGRESS: drt_violations improved 84.6 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 34.4 | repair_TNS best 7585.59 last 7585.59 rows 7 | before-window best 8154, window best 7585.59 | PROGRESS: repair_TNS improved 7.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 22.9 | drt_violations best 18464 last 18464 rows 6 | before-window best 188235, window best 18464 | PROGRESS: drt_violations improved 90.2 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 22.9 | drt_violations best 17066 last 17066 rows 8 | before-window best 188235, window best 17066 | PROGRESS: drt_violations improved 90.9 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 7.9 | drt_violations best 21688 last 21688 rows 5 | before-window best 209909, window best 21688 | PROGRESS: drt_violations improved 89.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 25.5 | drt_violations best 17316 last 17316 rows 8 | before-window best 186938, window best 17316 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 25.4 | drt_violations best 17316 last 17316 rows 8 | before-window best 186938, window best 17316 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 32.4 | drt_violations best 535 last 535 rows 16 | before-window best 179018, window best 535 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 23.0 | drt_violations best 6255 last 6255 rows 14 | before-window best 186614, window best 6255 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 26.1 | drt_violations best 9729 last 9729 rows 13 | before-window best 63405, window best 9729 | PROGRESS: drt_violations improved 84.7 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 26.1 | drt_violations best 6839 last 6839 rows 17 | before-window best 15788, window best 6839 | PROGRESS: drt_violations improved 56.7 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 19.8 | drt_violations best 46 last 46 rows 24 | before-window best 9162, window best 46 | PROGRESS: drt_violations improved 99.5 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 33.3 | drt_violations best 14603 last 14603 rows 3 | before-window best 120026, window best 14603 | PROGRESS: drt_violations improved 87.8 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 34.4 | drt_violations best 209 last 209 rows 13 | before-window best 119753, window best 209 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 28.7 | drt_violations best 82084 last 82084 rows 2 | before-window best 295045, window best 82084 | PROGRESS: drt_violations improved 72.2 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 34.3 | drt_violations best 125045 last 125045 rows 4 | before-window best 176733, window best 125045 | PROGRESS: drt_violations improved 29.2 % in window |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 13.3 | drt_violations best 2488 last 2488 rows 9 | before-window best 130214, window best 2488 | PROGRESS: drt_violations improved 98.1 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 31.3 | drt_violations best 8168 last 8168 rows 14 | before-window best 16899, window best 8168 | PROGRESS: drt_violations improved 51.7 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 19.6 | drt_violations best 540 last 540 rows 16 | before-window best 125872, window best 540 | PROGRESS: drt_violations improved 99.6 % in window |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 20:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 1, 'GRT-LABEL': 6, 'YOUNG': 72, 'NO-DATA': 26, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 32}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 38.3 | last meaningful line 18.5 h ago (287/1370 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 15.6 | drt_violations best 1 last 1 rows 53 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 82.3 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 26.1 | repair_Violations best 3121 last 3134 rows 151 | before-window best 10255, window best 3121 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 72.4 | last meaningful line 9.6 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 9.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 75.9 | last meaningful line 62.8 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 62.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 75.9 | last meaningful line 62.0 h ago (282/1367 lines) | NO-PROGRESS: no new non-iteration log line for 62.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 16.0 | grt rounds 2 overflow 5:35691 -> 10:20129 | GRT-LABEL: DESIGN-FAIL: overflow 20129 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 15.3 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 8.3 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 25.3 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 25.4 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 19.8 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2706214 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7071/7071 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2738372 | cbn_q11 | 3_3_place_gp | 0.5 | overflow best 0.099 last 0.099 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-2709229 | cbn_q11 | tt_setup_repair | 0.6 | repair_TNS best 264937 last 264937 rows 71 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-2973337 | hd_lep0N | 4_2_tapbal_grt | 0.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_h-2931283 | hd_lep0N_h | 3_3_place_gp | 0.4 | overflow best 0.0997 last 0.0997 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kit-1501243 | kit | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6970/6970 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kit-1523025 | kit | tt_setup_repair | 1.3 | repair_TNS best 94943.6 last 94943.6 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kit-1534553 | kit | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7430/7430 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kit-1542293 | kit | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1579650 | kit | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (445/445 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kit-1601420 | kit | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | tt_setup_repair_grt | 4.4 | last meaningful line 0.0 h ago (1604/1604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 8.7 | repair_TNS best 1.16908e+06 last 1.16908e+06 rows 4 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | np-2570985 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571190 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571225 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2571382 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | np-2729058 | np | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | np-2842743 | np | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | np-2858753 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2960193 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | np-2999504 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | np-3093156 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 28.2 | drt_violations best 472394 last 472394 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | abstract_exact | 8.8 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2024038-8813 | 2024038 | extract | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2401675-28099 | 2401675 | macros_only_19 | 1.1 | last meaningful line 0.0 h ago (437/437 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2404555-3830 | 2404555 | deck_pin | 1.1 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2535094-18992 | 2535094 | macros_only_1 | 1.0 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2537060-1034 | 2537060 | macros_only_18 | 1.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2698347-5215 | 2698347 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2779860-1429 | 2779860 | macros_only_3 | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2798661-17109 | 2798661 | merged.clip | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2987492-27263 | 2987492 | merged_3 | 0.5 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3457277-30390 | 3457277 | witness | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3467349-13293 | 3467349 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_18 | tiles_tiles_r23_T_t16_18 | drt | 0.0 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_13 | tiles_tiles_r23_T_t20_13 | drt | 0.1 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t23_13 | tiles_tiles_r23_T_t23_13 | drt | 0.2 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_13 | tiles_tiles_r23_T_t24_13 | drt | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_13 | tiles_tiles_r23_T_t27_13 | drt | 0.1 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_2 | tiles_tiles_r23_T_t2_2 | drt | 0.5 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_13 | tiles_tiles_r23_T_t7_13 | drt | 0.0 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_13 | tiles_tiles_r23_T_t8_13 | drt | 0.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 22.8 | last meaningful line 0.7 h ago (1286/2304 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 25.9 | drt_violations best 21489 last 21489 rows 4 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 26.3 | drt_violations best 313285 last 313285 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | 5_2_route | 2.8 | drt_violations best 1110 last 1353 rows 37 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 6_report | 25.4 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgland_e__103.68x1520.64_-2087239 | kvcore-kv3_hgland_e__103.68x1520.64_ | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (169/171 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 2.4 | repair_Viol best 238 last 238 rows 293 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_2_route | 2.5 | drt_violations best 26 last 26 rows 3 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 34.6 | last meaningful line 1.3 h ago (1296/2322 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 15.3 | last meaningful line 0.0 h ago (3624/3636 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 26.3 | drt_violations best 319971 last 319971 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 6_report | 12.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6688/6688 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6323/6323 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | tt_setup_repair | 1.5 | repair_TNS best 45152 last 45152 rows 96 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8286/8287 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kit-4035194 | kit | tt_setup_repair | 1.4 | repair_Violations best 488 last 488 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | np-1260963 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1261904 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262136 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | np-1262178 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | npkvhg-hooks-3589738 | npkvhg-hooks | tt_setup_repair | 0.4 | repair_Violations best 8855 last 8855 rows 54 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | npkvhg-hooks-3589784 | npkvhg-hooks | tt_setup_repair | 0.4 | repair_Violations best 12029 last 12029 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4006659 | cbn_q00 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 23.2 | last meaningful line 0.2 h ago (1299/1300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | postcts_gate_FF | 14.4 | last meaningful line 0.1 h ago (2692/2692 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kit-2450763 | kit | tt_setup_repair | 1.5 | repair_TNS best 467457 last 467457 rows 210 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kit-2577513 | kit | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (5788/5788 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair_grt | 23.9 | repair_Violations best 1746 last 1746 rows 29 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | np-3339812 | np | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | np-3339949 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | np-3340477 | np | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | np-3674878 | np | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 28.9 | last meaningful line 0.2 h ago (2348/3548 lines) | YOUNG: evidence 3.7 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 28.9 | last meaningful line 0.2 h ago (1303/1304 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 19.3 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-kit-2261153 | kit | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (4151/4151 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 19.6 | last meaningful line 2.8 h ago (318/1328 lines) | YOUNG: evidence 3.4 h < 6 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 34.6 | last meaningful line 1.3 h ago (312/1320 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 10.4 | drt_violations best 14161 last 14161 rows 5 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | eco2-base-3048243 | eco2-base | signoff | 0.7 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | eco2-base-3138797 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | np-3344943 | np | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | np-3415491 | np | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | so_3653416_ff_87151 | so_3653416_ff_87151 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | so_3653416_tt_87151 | so_3653416_tt_87151 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 5119.45 last 5119.45 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | postcts_gate_FF | 13.8 | last meaningful line 0.1 h ago (779/779 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | generate_abstract | 15.5 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-2479996-25073 | 2479996 | signoff | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 32.5 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 15.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 1.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 33.8 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 19.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 27.3 | drt_violations best 5390 last 5390 rows 23 | before-window best 16323, window best 5390 | PROGRESS: drt_violations improved 67.0 % in window |  |
| epyc10 | dpkit-kit-1562439 | kit | 5_1_grt | 1.4 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | tt_setup_repair_grt | 4.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 30.1 | drt_violations best 176 last 177 rows 40 | before-window best 1676, window best 176 | PROGRESS: drt_violations improved 89.5 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 39.3 | drt_violations best 94 last 94 rows 43 | before-window best 99, window best 94 | PROGRESS: drt_violations improved 5.1 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 21.6 | drt_violations best 5 last 5 rows 44 | before-window best 46, window best 5 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 26.0 | drt_violations best 8168 last 8168 rows 14 | before-window best 23486, window best 8168 | PROGRESS: drt_violations improved 65.2 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 26.0 | drt_violations best 8168 last 8168 rows 14 | before-window best 23486, window best 8168 | PROGRESS: drt_violations improved 65.2 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 26.2 | drt_violations best 15209 last 15209 rows 10 | before-window best 189376, window best 15209 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 25.8 | drt_violations best 4557 last 4557 rows 23 | before-window best 16309, window best 4557 | PROGRESS: drt_violations improved 72.1 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 23.5 | drt_violations best 2144 last 11000 rows 18 | before-window best 13302, window best 2144 | PROGRESS: drt_violations improved 83.9 % in window |  |
| epyc7 | kvcore-kv3_hgland_e__129.6x1520.64_-2102485 | kvcore-kv3_hgland_e__129.6x1520.64_ | 4_1_cts | 0.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 34.6 | repair_TNS best 6863.2 last 6863.2 rows 15 | before-window best 8154, window best 6863.2 | PROGRESS: repair_TNS improved 15.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 23.2 | drt_violations best 17657 last 17657 rows 7 | before-window best 188235, window best 17657 | PROGRESS: drt_violations improved 90.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 23.2 | drt_violations best 16323 last 16323 rows 9 | before-window best 188235, window best 16323 | PROGRESS: drt_violations improved 91.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 8.2 | drt_violations best 20068 last 20068 rows 6 | before-window best 209909, window best 20068 | PROGRESS: drt_violations improved 90.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 25.7 | drt_violations best 16700 last 16700 rows 9 | before-window best 186938, window best 16700 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 16700 last 16700 rows 9 | before-window best 186938, window best 16700 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-516938 | col_h9_r1__t1 | 5_1_grt | 1.1 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 32.7 | drt_violations best 412 last 419 rows 18 | before-window best 179018, window best 412 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 23.2 | drt_violations best 6255 last 6255 rows 14 | before-window best 186614, window best 6255 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 26.4 | drt_violations best 8949 last 8949 rows 14 | before-window best 45851, window best 8949 | PROGRESS: drt_violations improved 80.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 26.4 | drt_violations best 6839 last 12670 rows 18 | before-window best 15788, window best 6839 | PROGRESS: drt_violations improved 56.7 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 20.0 | drt_violations best 46 last 46 rows 25 | before-window best 4746, window best 46 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 33.6 | drt_violations best 14603 last 14603 rows 3 | before-window best 120026, window best 14603 | PROGRESS: drt_violations improved 87.8 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 34.7 | drt_violations best 20 last 20 rows 39 | before-window best 119753, window best 20 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 28.9 | drt_violations best 82084 last 82084 rows 2 | before-window best 295045, window best 82084 | PROGRESS: drt_violations improved 72.2 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 34.5 | drt_violations best 125045 last 125045 rows 4 | before-window best 176733, window best 125045 | PROGRESS: drt_violations improved 29.2 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 10.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 13.6 | drt_violations best 679 last 679 rows 12 | before-window best 130214, window best 679 | PROGRESS: drt_violations improved 99.5 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 31.5 | drt_violations best 7454 last 7454 rows 15 | before-window best 16899, window best 7454 | PROGRESS: drt_violations improved 55.9 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 19.8 | drt_violations best 504 last 504 rows 17 | before-window best 125872, window best 504 | PROGRESS: drt_violations improved 99.6 % in window |  |

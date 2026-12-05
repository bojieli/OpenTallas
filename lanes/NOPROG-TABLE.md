# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'UNSIGNABLE': 2, 'GRT-LABEL': 15, 'YOUNG': 62, 'NO-DATA': 6, 'KEEP': 5, 'PROGRESS': 40}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 36.1 | last meaningful line 16.3 h ago (287/1366 lines) | NO-PROGRESS: no new non-iteration log line for 16.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | tt_setup_repair_grt | 23.6 | repair_Violations best 4133 last 4206 rows 136 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -689.35 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 32.4 | repair_TNS best 13371.1 last 13371.1 rows 2 | before-window best 13495.9, window best 13371.1 | NO-PROGRESS: repair_TNS best 13371.1 vs 13495.9 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 80.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 23.9 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 70.2 | last meaningful line 7.4 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 7.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 73.7 | last meaningful line 61.0 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 61.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 73.6 | last meaningful line 60.2 h ago (282/1366 lines) | NO-PROGRESS: no new non-iteration log line for 60.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 25.0 | grt rounds 8 overflow 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 -> 40:883 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:48811 -> 10:38990 | GRT-LABEL: DESIGN-FAIL: overflow 38990 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 20.4 | grt rounds 5 overflow 5:123680 -> 10:6541 -> 15:2625 -> 20:1905 -> 25:995 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 13.8 | grt rounds 2 overflow 5:35691 -> 10:20129 | GRT-LABEL: DESIGN-FAIL: overflow 20129 at round 10 > 1000 |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 0.2 | grt rounds 2 overflow 5:15595 -> 10:13536 | GRT-LABEL: DESIGN-FAIL: overflow 13536 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 13.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 6.1 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: overflow 69716 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 23.1 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 12.2 | grt rounds 2 overflow 5:12478 -> 10:7736 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 23.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 21.6 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 5_1_grt | 9.5 | grt rounds 2 overflow 5:58795 -> 10:43144 | GRT-LABEL: DESIGN-FAIL: overflow 43144 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 17.3 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 32.4 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 17.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-634047 | cbn_q01 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl5cc92dfe-636316 | cbn_q11 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6314/6314 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (7307/7307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | pregrt_ff_hold | 2.7 | last meaningful line 0.0 h ago (2504/2504 lines) | YOUNG: evidence 0.5 h < 2.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | pregrt_ff_hold | 6.5 | repair_TNS best 1280.56 last 1280.56 rows 348 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | otc-518050-14155 | 518050 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 25.7 | last meaningful line 0.3 h ago (1300/1301 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (288/289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | eco2-fin-562263 | eco2-fin | 6_report | 0.3 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-356417-17504 | 356417 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-411135-29128 | 411135 | deck_pin | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-463939-26933 | 463939 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-494958-17289 | 494958 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_643063_ff_97791 | so_643063_ff_97791 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | so_643063_tt_97791 | so_643063_tt_97791 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | eco2-base-2423591 | eco2-base | signoff | 2.0 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | otc-2328987-24892 | 2328987 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-2404125-14042 | 2404125 | grt_D | 0.4 | last meaningful line 0.3 h ago (70/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-3586570-11530 | 3586570 | signoff | 1.5 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | so_3034300_pg_33292 | so_3034300_pg_33292 | pg_check | 0.1 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_3040542_pg_35832 | so_3040542_pg_35832 | pg_check | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_3046146_pg_88640 | so_3046146_pg_88640 | pg_check | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_23 | tiles_tiles_r23_T_t12_23 | drt | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_23 | tiles_tiles_r23_T_t17_23 | drt | 0.1 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_1 | tiles_tiles_r23_T_t21_1 | drt | 0.3 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t23_23 | tiles_tiles_r23_T_t23_23 | drt | 0.2 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_9 | tiles_tiles_r23_T_t28_9 | drt | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t29_16 | tiles_tiles_r23_T_t29_16 | drt | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_23 | tiles_tiles_r23_T_t2_23 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t9_9 | tiles_tiles_r23_T_t9_9 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | abstract_exact | 15.7 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 20.6 | last meaningful line 3.5 h ago (1288/2335 lines) | YOUNG: evidence 4.1 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 23.6 | drt_violations best 281423 last 281423 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 24.1 | last meaningful line 0.3 h ago (1296/1297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | abstract_exact | 22.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | 5_2_route | 0.6 | drt_violations best 1152 last 1152 rows 21 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_2_route | 18.7 | drt_violations best 7824 last 7824 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | so_3390948_pg_92091 | so_3390948_pg_92091 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | tt_setup_repair_grt | 32.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 13.0 | last meaningful line 0.2 h ago (1289/2293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 24.1 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 20.9 | drt_violations best 62984 last 62984 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 20.9 | drt_violations best 47067 last 47067 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 5.9 | drt_violations best 70704 last 70704 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 5.9 | drt_violations best 168 last 190 rows 35 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_2_route | 10.6 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 5.9 | drt_violations best 175 last 186 rows 37 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 20.9 | repair_Remaining best 49075 last 49075 rows 370 | YOUNG: evidence 2.8 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 30.4 | drt_violations best 31961 last 31961 rows 3 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_2_route | 8.4 | drt_violations best 296399 last 296399 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | hat_gate_before_TT | 18.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 10.0 | last meaningful line 0.3 h ago (286/1293 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1174983 | ot_s81sl_leaf__t74 | 3_3_place_gp | 0.5 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | eco2-fin-1599433 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 26.6 | last meaningful line 0.7 h ago (1292/2304 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 26.7 | last meaningful line 0.2 h ago (1161/1161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 26.6 | drt_violations best 80243 last 80243 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 17.1 | last meaningful line 0.0 h ago (3483/3544 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | abstract_exact | 32.3 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 20.3 | drt_violations best 80023 last 80023 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | generate_abstract | 11.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 8.1 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 11.3 | drt_violations best 130214 last 130214 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 181195 last 181195 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | hat_gate_after_TT | 11.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 13.3 | drt_violations best 89059 last 89059 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | eco2-fin-583768 | eco2-fin | 5_3_fillcell | 0.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 30.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 13.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 31.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 17.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 22.2 | drt_violations best 0 last 0 rows 33 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 25.1 | drt_violations best 6224 last 6224 rows 17 | before-window best 47067, window best 6224 | PROGRESS: drt_violations improved 86.8 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 28.0 | drt_violations best 5803 last 5803 rows 20 | before-window best 17657, window best 5803 | PROGRESS: drt_violations improved 67.1 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 34.5 | drt_violations best 4646 last 4646 rows 16 | before-window best 113812, window best 4646 | PROGRESS: drt_violations improved 95.9 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 27.6 | drt_violations best 179 last 179 rows 30 | before-window best 84604, window best 179 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 25.7 | drt_violations best 2264 last 2264 rows 23 | before-window best 7281, window best 2264 | PROGRESS: drt_violations improved 68.9 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 36.8 | drt_violations best 94 last 94 rows 42 | before-window best 101, window best 94 | PROGRESS: drt_violations improved 6.9 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 19.1 | drt_violations best 10 last 10 rows 31 | before-window best 228, window best 10 | PROGRESS: drt_violations improved 95.6 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 13.1 | drt_violations best 1 last 1 rows 51 | before-window best 131861, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 23.8 | drt_violations best 12869 last 12869 rows 11 | before-window best 189376, window best 12869 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 23.8 | drt_violations best 12869 last 12869 rows 11 | before-window best 189376, window best 12869 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | tt_setup_repair_grt | 13.5 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 23.9 | drt_violations best 20157 last 20157 rows 5 | before-window best 189376, window best 20157 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 23.6 | drt_violations best 6892 last 6892 rows 13 | before-window best 59761, window best 6892 | PROGRESS: drt_violations improved 88.5 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 23.2 | drt_violations best 185879 last 185879 rows 1 | before-window best 185879, window best 185879 | PROGRESS: drt_violations: active iteration at 41374 < best completed total 185879 (in-iter |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 21.3 | drt_violations best 4704 last 4704 rows 14 | before-window best 18861, window best 4704 | PROGRESS: drt_violations improved 75.1 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 14.7 | repair_TNS best 3153.24 last 3153.24 rows 89 | before-window best 31497.4, window best 3153.24 | PROGRESS: repair_TNS improved 90.0 % in window |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_1_grt | 0.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 23.5 | drt_violations best 3378 last 3378 rows 8 | before-window best 166341, window best 3378 | PROGRESS: drt_violations improved 98.0 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 23.5 | drt_violations best 2241 last 2241 rows 11 | before-window best 166341, window best 2241 | PROGRESS: drt_violations improved 98.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 6.0 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 23.5 | drt_violations best 23606 last 23606 rows 4 | before-window best 186938, window best 23606 | PROGRESS: drt_violations improved 87.4 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 23.4 | drt_violations best 45851 last 45851 rows 3 | before-window best 186938, window best 45851 | PROGRESS: drt_violations improved 75.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 21.0 | drt_violations best 12567 last 12567 rows 9 | before-window best 186614, window best 12567 | PROGRESS: drt_violations improved 93.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 23.5 | drt_violations best 3687 last 4213 rows 18 | before-window best 15692, window best 3687 | PROGRESS: drt_violations improved 76.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 24.1 | drt_violations best 15293 last 15293 rows 10 | before-window best 186938, window best 15293 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 27.7 | drt_violations best 4520 last 5140 rows 26 | before-window best 13860, window best 4520 | PROGRESS: drt_violations improved 67.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 24.1 | drt_violations best 8660 last 8660 rows 14 | before-window best 41866, window best 8660 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 32.0 | drt_violations best 3 last 3 rows 51 | before-window best 5, window best 3 | PROGRESS: drt_violations improved 40.0 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 17.8 | drt_violations best 46 last 46 rows 23 | before-window best 16393, window best 46 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 31.3 | drt_violations best 120026 last 120026 rows 1 | before-window best 120026, window best 120026 | PROGRESS: drt_violations: active iteration at 68348 < best completed total 120026 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 32.4 | drt_violations best 119753 last 119753 rows 1 | before-window best 119753, window best 119753 | PROGRESS: drt_violations: active iteration at 38418 < best completed total 119753 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 26.7 | drt_violations best 295045 last 295045 rows 1 | before-window best 295045, window best 295045 | PROGRESS: drt_violations: active iteration at 212027 < best completed total 295045 (in-ite |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 32.3 | drt_violations best 159184 last 159184 rows 3 | before-window best 326620, window best 159184 | PROGRESS: drt_violations improved 51.3 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 8.6 | last meaningful line 0.1 h ago (9709/9709 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 13.0 | drt_violations best 1 last 1 rows 36 | before-window best 104233, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 29.3 | drt_violations best 102499 last 102499 rows 2 | before-window best 331169, window best 102499 | PROGRESS: drt_violations improved 69.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 17.2 | drt_violations best 4004 last 4004 rows 23 | before-window best 11404, window best 4004 | PROGRESS: drt_violations improved 64.9 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 29.3 | drt_violations best 9173 last 9173 rows 13 | before-window best 17997, window best 9173 | PROGRESS: drt_violations improved 49.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 17.6 | drt_violations best 2028 last 2028 rows 9 | before-window best 125872, window best 2028 | PROGRESS: drt_violations improved 98.4 % in window |  |

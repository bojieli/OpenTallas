# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'UNSIGNABLE': 3, 'GRT-LABEL': 13, 'YOUNG': 56, 'NO-DATA': 9, 'KEEP': 5, 'PROGRESS': 43}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 35.6 | last meaningful line 15.7 h ago (287/1365 lines) | NO-PROGRESS: no new non-iteration log line for 15.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | tt_setup_repair_grt | 23.1 | repair_Viol best 933 last 933 rows 19 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -689.35 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 79.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 23.4 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | tt_setup_repair_grt | 17.5 | last meaningful line 0.0 h ago (41/41 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -336.77 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 69.7 | last meaningful line 6.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 6.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 73.2 | last meaningful line 60.6 h ago (281/1376 lines) | NO-PROGRESS: no new non-iteration log line for 60.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 73.1 | last meaningful line 59.8 h ago (282/1366 lines) | NO-PROGRESS: no new non-iteration log line for 59.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 76.2 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 76.1 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 24.5 | grt rounds 8 overflow 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 -> 40:883 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 19.9 | grt rounds 5 overflow 5:123680 -> 10:6541 -> 15:2625 -> 20:1905 -> 25:995 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 13.3 | grt rounds 2 overflow 5:35691 -> 10:20129 | GRT-LABEL: DESIGN-FAIL: overflow 20129 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 12.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: overflow 46252 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 5.6 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: overflow 69716 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 22.6 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 11.7 | grt rounds 2 overflow 5:12478 -> 10:7736 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 22.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 21.1 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 9.5 | grt rounds 2 overflow 5:87007 -> 10:45784 | GRT-LABEL: DESIGN-FAIL: overflow 45784 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 5_1_grt | 9.0 | grt rounds 2 overflow 5:58795 -> 10:43144 | GRT-LABEL: DESIGN-FAIL: overflow 43144 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 16.8 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 17.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 21.7 | drt_violations best 39 last 39 rows 16 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5962/5962 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | pregrt_ff_hold | 2.2 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | pregrt_ff_hold | 6.0 | repair_TNS best 68356.1 last 68356.1 rows 2666 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 25.5 | last meaningful line 0.1 h ago (1298/1299 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | hat_gate_before_FF | 7.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco-abs-510612 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-fin-562263 | eco2-fin | 6_report | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-356417-17504 | 356417 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-411135-29128 | 411135 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-463939-26933 | 463939 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-494958-17289 | 494958 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81_bfwing__t1-2026573 | ot_s81_bfwing__t1 | 2_2_floorplan_macro | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | eco2-base-2423591 | eco2-base | signoff | 1.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | otc-2033591-29810 | 2033591 | rep_hold | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3586570-11530 | 3586570 | signoff | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | so_2686068_pg_60312 | so_2686068_pg_60312 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc2 | so_917482_ff_52781 | so_917482_ff_52781 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc2 | so_917482_tt_52781 | so_917482_tt_52781 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc2 | tiles_tiles_r23_T_t16_1 | tiles_tiles_r23_T_t16_1 | drt | 1.0 | last meaningful line 0.0 h ago (735/735 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_8 | tiles_tiles_r23_T_t16_8 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t18_8 | tiles_tiles_r23_T_t18_8 | drt | 0.2 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_8 | tiles_tiles_r23_T_t22_8 | drt | 0.0 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_8 | tiles_tiles_r23_T_t24_8 | drt | 0.2 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_23 | tiles_tiles_r23_T_t5_23 | drt | 0.1 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_8 | tiles_tiles_r23_T_t7_8 | drt | 0.1 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_9 | tiles_tiles_r23_T_t8_9 | drt | 0.1 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 20.1 | last meaningful line 3.0 h ago (1288/2329 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 23.1 | drt_violations best 281423 last 281423 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 23.6 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | postcts_gate_TT | 0.1 | last meaningful line 0.0 h ago (355/355 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3390948_ff_92091 | so_3390948_ff_92091 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | so_3390948_tt_92091 | so_3390948_tt_92091 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | tt_setup_measure_grt | 12.5 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (2364/3452 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 23.6 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 20.4 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 20.4 | drt_violations best 62984 last 62984 rows 2 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 5.4 | drt_violations best 209909 last 209909 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 5.4 | drt_violations best 178 last 178 rows 15 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_2_route | 10.1 | last meaningful line 0.2 h ago (1279/1280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 5.4 | drt_violations best 184 last 184 rows 17 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1019732 | col_h9_r2__t1 | 5_2_route | 5.5 | drt_violations best 174 last 190 rows 28 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | postcts_gate_FF | 13.0 | last meaningful line 0.0 h ago (1045/1045 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 20.4 | last meaningful line 2.0 h ago (1292/2341 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 29.9 | drt_violations best 45017 last 45017 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_2_route | 7.9 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1174983 | ot_s81sl_leaf__t74 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | eco2-base-3809808 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 26.1 | last meaningful line 0.2 h ago (1292/2296 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 26.2 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 26.1 | drt_violations best 80243 last 80243 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 16.6 | last meaningful line 0.2 h ago (1284/2294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | hat_gate_before_FF | 31.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | generate_abstract | 31.8 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 19.8 | drt_violations best 80023 last 80023 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_2_route | 10.8 | drt_violations best 14 last 14 rows 16 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 3.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 10.8 | drt_violations best 130214 last 130214 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 181195 last 181195 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 5_1_grt | 11.0 | last meaningful line 0.2 h ago (305/1476 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 12.8 | drt_violations best 89059 last 89059 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | otc-3012380-893 | 3012380 | signoff | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-3478802 | eco2-base | signoff | 0.9 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 29.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 13.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 31.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 16.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 24.6 | drt_violations best 6692 last 6692 rows 16 | before-window best 62984, window best 6692 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 27.5 | drt_violations best 6081 last 6081 rows 19 | before-window best 18464, window best 6081 | PROGRESS: drt_violations improved 67.1 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 34.2 | drt_violations best 5063 last 5063 rows 15 | before-window best 113812, window best 5063 | PROGRESS: drt_violations improved 95.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 27.3 | drt_violations best 179 last 179 rows 30 | before-window best 342227, window best 179 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 25.4 | drt_violations best 2264 last 2264 rows 23 | before-window best 7281, window best 2264 | PROGRESS: drt_violations improved 68.9 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 36.6 | drt_violations best 94 last 94 rows 42 | before-window best 109, window best 94 | PROGRESS: drt_violations improved 13.8 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 18.9 | drt_violations best 11 last 11 rows 30 | before-window best 524, window best 11 | PROGRESS: drt_violations improved 97.9 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 12.9 | drt_violations best 1 last 1 rows 51 | before-window best 131861, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 23.3 | drt_violations best 15209 last 15209 rows 10 | before-window best 189376, window best 15209 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 23.3 | drt_violations best 15209 last 15209 rows 10 | before-window best 189376, window best 15209 | PROGRESS: drt_violations improved 92.0 % in window |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | tt_setup_repair_grt | 13.0 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 15.2 | drt_violations best 0 last 0 rows 36 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 23.4 | drt_violations best 23486 last 23486 rows 4 | before-window best 189376, window best 23486 | PROGRESS: drt_violations improved 87.6 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 23.1 | drt_violations best 8042 last 8042 rows 12 | before-window best 193428, window best 8042 | PROGRESS: drt_violations improved 95.8 % in window |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 21.6 | drt_violations best 3 last 3 rows 41 | before-window best 30, window best 3 | PROGRESS: drt_violations improved 90.0 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 22.7 | drt_violations best 185879 last 185879 rows 1 | before-window best 185879, window best 185879 | PROGRESS: drt_violations: active iteration at 102345 < best completed total 185879 (in-ite |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 20.8 | drt_violations best 5404 last 5404 rows 13 | before-window best 35558, window best 5404 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 18.2 | repair_TNS best 0 last 0 rows 135 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 14.2 | repair_TNS best 6537.33 last 6537.33 rows 69 | before-window best 31497.4, window best 6537.33 | PROGRESS: repair_TNS improved 79.2 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 31.9 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 31.9 | repair_TNS best 14767.9 last 14767.9 rows 5 | before-window best 15362.7, window best 14767.9 | PROGRESS: repair_TNS improved 3.9 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 23.0 | drt_violations best 8482 last 8482 rows 4 | before-window best 166341, window best 8482 | PROGRESS: drt_violations improved 94.9 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 23.0 | drt_violations best 3708 last 3708 rows 7 | before-window best 166341, window best 3708 | PROGRESS: drt_violations improved 97.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 23.0 | drt_violations best 45851 last 45851 rows 3 | before-window best 186938, window best 45851 | PROGRESS: drt_violations improved 75.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 22.9 | drt_violations best 45851 last 45851 rows 3 | before-window best 186938, window best 45851 | PROGRESS: drt_violations improved 75.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 20.5 | drt_violations best 13387 last 13387 rows 8 | before-window best 186614, window best 13387 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 23.0 | drt_violations best 3876 last 3876 rows 16 | before-window best 36295, window best 3876 | PROGRESS: drt_violations improved 89.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 23.6 | drt_violations best 16700 last 16700 rows 9 | before-window best 186938, window best 16700 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 27.2 | drt_violations best 4611 last 4611 rows 21 | before-window best 14536, window best 4611 | PROGRESS: drt_violations improved 68.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 23.6 | drt_violations best 9183 last 9183 rows 13 | before-window best 57995, window best 9183 | PROGRESS: drt_violations improved 84.2 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 31.5 | drt_violations best 3 last 3 rows 51 | before-window best 7, window best 3 | PROGRESS: drt_violations improved 57.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 17.3 | drt_violations best 46 last 46 rows 23 | before-window best 31820, window best 46 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 30.8 | drt_violations best 120026 last 120026 rows 1 | before-window best 120026, window best 120026 | PROGRESS: drt_violations: active iteration at 89988 < best completed total 120026 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 31.9 | drt_violations best 119753 last 119753 rows 1 | before-window best 119753, window best 119753 | PROGRESS: drt_violations: active iteration at 46114 < best completed total 119753 (in-iter |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 26.2 | drt_violations best 295045 last 295045 rows 1 | before-window best 295045, window best 295045 | PROGRESS: drt_violations: active iteration at 231577 < best completed total 295045 (in-ite |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 29.1 | drt_violations best 4719 last 4719 rows 16 | before-window best 105159, window best 4719 | PROGRESS: drt_violations improved 95.5 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 31.8 | drt_violations best 159184 last 159184 rows 3 | before-window best 326620, window best 159184 | PROGRESS: drt_violations improved 51.3 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 8.1 | last meaningful line 0.0 h ago (9459/9459 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 12.5 | drt_violations best 50 last 50 rows 12 | before-window best 104233, window best 50 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 28.8 | drt_violations best 102499 last 102499 rows 2 | before-window best 331169, window best 102499 | PROGRESS: drt_violations improved 69.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 16.7 | drt_violations best 4081 last 4081 rows 20 | before-window best 11404, window best 4081 | PROGRESS: drt_violations improved 64.2 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 28.8 | drt_violations best 10565 last 10565 rows 12 | before-window best 18959, window best 10565 | PROGRESS: drt_violations improved 44.3 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 17.1 | drt_violations best 2280 last 2280 rows 7 | before-window best 125872, window best 2280 | PROGRESS: drt_violations improved 98.2 % in window |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'UNSIGNABLE': 2, 'GRT-LABEL': 13, 'YOUNG': 70, 'NO-DATA': 13, 'KEEP': 5, 'PROGRESS': 41}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 34.1 | last meaningful line 14.3 h ago (287/1360 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:46315 -> 10:22071 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -560.60 ps (< -300, gate TT >= -42); job age 11 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 18.6 | last meaningful line 7.0 h ago (1291/2322 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 30.4 | grt_overflow best 0 last 3123 rows 2 | before-window best 0, window best 3123 | NO-PROGRESS: grt_overflow best 3123 vs 0 before window: < 2 % in 6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 30.4 | repair_TNS best 19784.8 last 19784.8 rows 3 | before-window best 20173.2, window best 19784.8 | NO-PROGRESS: repair_TNS best 19784.8 vs 20173.2 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 78.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 21.9 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 24.7 | last meaningful line 6.3 h ago (1288/2317 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 71.7 | last meaningful line 59.4 h ago (281/1376 lines) | NO-PROGRESS: no new non-iteration log line for 59.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 71.6 | last meaningful line 58.6 h ago (282/1365 lines) | NO-PROGRESS: no new non-iteration log line for 58.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 74.7 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 74.6 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 23.0 | grt rounds 7 overflow 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:48811 -> 10:38990 | GRT-LABEL: DESIGN-FAIL: overflow 38990 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 18.4 | grt rounds 4 overflow 5:123680 -> 10:6541 -> 15:2625 -> 20:1905 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 21.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: overflow 46252 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:2144 -> 10:1575 | GRT-LABEL: DESIGN-FAIL: overflow 1575 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:2180 -> 10:1598 | GRT-LABEL: DESIGN-FAIL: overflow 1598 at round 10 > 1000 |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 10.2 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: overflow 7255 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 21.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 16.0 | grt rounds 2 overflow 5:62390 -> 10:62948 | GRT-LABEL: DESIGN-FAIL: overflow 62948 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 19.6 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 8.0 | grt rounds 2 overflow 5:87007 -> 10:45784 | GRT-LABEL: DESIGN-FAIL: overflow 45784 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 20.2 | drt_violations best 52787 last 52787 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-337296 | serdes__t1 | hat_gate_before_FF | 3.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5342/5342 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | tt_setup_repair | 4.5 | repair_TNS best 21362.4 last 21362.4 rows 3065 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 17.9 | last meaningful line 6.0 h ago (1293/2328 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | hat_gate_after_TT | 24.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | abstract_exact | 15.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 11.4 | drt_violations best 1 last 1 rows 49 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | eco2-base-3072635 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-793727 | eco2-base | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | eco2-fin-3291777 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3280022-31291 | 3280022 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3297219-26533 | 3297219 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_2_route | 11.7 | drt_violations best 7805 last 7805 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | eco2-fin-2169311 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | so_1874301_ff_20961 | so_1874301_ff_20961 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_1874301_tt_20961 | so_1874301_tt_20961 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_223481_pg_38036 | so_223481_pg_38036 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | so_4097583_pg_31737 | so_4097583_pg_31737 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t11_1 | tiles_tiles_r23_T_t11_1 | drt | 0.1 | last meaningful line 0.0 h ago (449/449 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_1 | tiles_tiles_r23_T_t12_1 | drt | 0.7 | last meaningful line 0.0 h ago (673/673 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_16 | tiles_tiles_r23_T_t21_16 | drt | 0.1 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_4 | tiles_tiles_r23_T_t21_4 | drt | 0.1 | last meaningful line 0.0 h ago (589/589 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_8 | tiles_tiles_r23_T_t21_8 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_8 | tiles_tiles_r23_T_t26_8 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_8 | tiles_tiles_r23_T_t27_8 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_8 | tiles_tiles_r23_T_t4_8 | drt | 0.1 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 13.7 | drt_violations best 22859 last 22859 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 18.6 | last meaningful line 1.5 h ago (1288/2311 lines) | YOUNG: evidence 2.1 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 21.6 | last meaningful line 0.5 h ago (1294/1295 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 22.1 | last meaningful line 4.0 h ago (1289/2339 lines) | YOUNG: evidence 5.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 21.5 | drt_violations best 158165 last 158165 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2956100 | dsdv_slice_lepw_mu_C__t1 | 2_1_floorplan | 2.5 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 68.1 |  | NO-DATA: no log found |  |
| epyc7 | so_967594_pg_67613 | so_967594_pg_67613 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 21.5 | drt_violations best 166341 last 166341 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 21.5 | drt_violations best 39913 last 39913 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 11.0 | repair_Remaining best 83482 last 83482 rows 159 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 4.0 | last meaningful line 3.2 h ago (1287/2328 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 18.9 | last meaningful line 0.5 h ago (1298/1299 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 18.9 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 3.9 | last meaningful line 0.5 h ago (1298/1299 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 21.4 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 3.9 | drt_violations best 103214 last 103214 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_1_grt | 8.6 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 3.9 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1019732 | col_h9_r2__t1 | 5_2_route | 4.0 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (278/1286 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 21.1 | last meaningful line 0.0 h ago (281/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_2_route | 19.1 | drt_violations best 116418 last 116418 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 18.9 | last meaningful line 0.5 h ago (1292/2311 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 28.4 | drt_violations best 179018 last 179018 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | merged_gds_drc | 26.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 19.0 | drt_violations best 19436 last 19436 rows 4 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-421087 | col_h9_r2__t1 | 5_2_route | 4.1 | drt_violations best 1056 last 1056 rows 7 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | postcts_gate_TT | 6.4 | last meaningful line 0.0 h ago (984/984 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | tt_setup_repair_grt | 7.5 | last meaningful line 0.0 h ago (1400/1400 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-base-3809808 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 24.6 | repair_Violations best 183 last 323 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 24.7 | last meaningful line 0.2 h ago (2333/2535 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 29.3 | last meaningful line 0.7 h ago (1305/1306 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 30.4 | drt_violations best 119753 last 119753 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 24.6 | last meaningful line 0.5 h ago (1298/1299 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 24.7 | last meaningful line 0.7 h ago (1306/1307 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 15.1 | last meaningful line 0.5 h ago (2330/3420 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | tt_setup_repair_grt | 15.3 | repair_Violations best 3942 last 3942 rows 9 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair_grt | 30.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 18.3 | last meaningful line 0.1 h ago (295/296 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_2_route | 9.3 | drt_violations best 46253 last 46253 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | postcts_gate_FF | 6.1 | last meaningful line 0.0 h ago (52716/52716 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 86.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 2.1 |  | NO-DATA: no log found |  |
| intel1 | otc-3213086-31622 | 3213086 | signoff | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 11.0 | drt_violations best 104233 last 104233 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | abstract_exact | 11.4 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | tt_setup_repair | 3.7 | repair_TNS best 6939.85 last 6939.85 rows 333 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 27.3 | drt_violations best 331169 last 331169 rows 1 | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | tt_setup_repair_grt | 9.5 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 11.3 | last meaningful line 0.2 h ago (311/312 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 14.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 28.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 11.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 29.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 15.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 23.1 | drt_violations best 8837 last 8837 rows 13 | before-window best 188235, window best 8837 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 26.0 | drt_violations best 7161 last 7161 rows 15 | before-window best 47067, window best 7161 | PROGRESS: drt_violations improved 84.8 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 23.0 | drt_violations best 4557 last 4557 rows 23 | before-window best 43845, window best 4557 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 32.7 | drt_violations best 11942 last 11942 rows 11 | before-window best 164333, window best 11942 | PROGRESS: drt_violations improved 92.7 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 25.8 | drt_violations best 218 last 218 rows 23 | before-window best 342227, window best 218 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 23.9 | drt_violations best 2767 last 6389 rows 18 | before-window best 10024, window best 2767 | PROGRESS: drt_violations improved 72.4 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 35.1 | drt_violations best 94 last 94 rows 42 | before-window best 109, window best 94 | PROGRESS: drt_violations improved 13.8 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 17.4 | drt_violations best 46 last 46 rows 26 | before-window best 4746, window best 46 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 17997 last 17997 rows 7 | before-window best 189376, window best 17997 | PROGRESS: drt_violations improved 90.5 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 17499 last 17499 rows 8 | before-window best 189376, window best 17499 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 11.1 | drt_violations best 4 last 4 rows 48 | before-window best 7, window best 4 | PROGRESS: drt_violations improved 42.9 % in window |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 13.9 | drt_violations best 24770 last 24770 rows 3 | before-window best 161219, window best 24770 | PROGRESS: drt_violations improved 84.6 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 21.9 | drt_violations best 189376 last 189376 rows 1 | before-window best 189376, window best 189376 | PROGRESS: drt_violations: active iteration at 69670 < best completed total 189376 (in-iter |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 21.6 | drt_violations best 13194 last 13194 rows 9 | before-window best 193428, window best 13194 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 21.6 | drt_violations best 378080 last 378080 rows 1 | before-window best 378080, window best 378080 | PROGRESS: drt_violations: active iteration at 339374 < best completed total 378080 (in-ite |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 20.1 | drt_violations best 669 last 669 rows 11 | before-window best 239535, window best 669 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 21.2 | drt_violations best 185879 last 185879 rows 1 | before-window best 185879, window best 185879 | PROGRESS: drt_violations: active iteration at 180272 < best completed total 185879 (in-ite |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | pregrt_ff_hold | 11.8 | repair_TNS best 0 last 0 rows 691 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 19.3 | drt_violations best 8909 last 8909 rows 11 | before-window best 43421, window best 8909 | PROGRESS: drt_violations improved 79.5 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 16.7 | repair_TNS best 10001.2 last 10001.2 rows 78 | before-window best 37879.4, window best 10001.2 | PROGRESS: repair_TNS improved 73.6 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 12.7 | repair_TNS best 15988 last 15988 rows 35 | before-window best 31497.4, window best 15988 | PROGRESS: repair_TNS improved 49.2 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 21.1 | drt_violations best 8101 last 8101 rows 4 | before-window best 109727, window best 8101 | PROGRESS: drt_violations improved 92.6 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 22.1 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 4768 last 4768 rows 14 | before-window best 104328, window best 4768 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 16.0 | last meaningful line 0.1 h ago (3670/3695 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 4964 last 4964 rows 13 | before-window best 176451, window best 4964 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 22.1 | drt_violations best 18562 last 18562 rows 6 | before-window best 186938, window best 18562 | PROGRESS: drt_violations improved 90.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 25.7 | drt_violations best 5318 last 5318 rows 15 | before-window best 20144, window best 5318 | PROGRESS: drt_violations improved 73.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 22.1 | drt_violations best 12072 last 12072 rows 11 | before-window best 180234, window best 12072 | PROGRESS: drt_violations improved 93.3 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 30.0 | drt_violations best 3 last 3 rows 51 | before-window best 7, window best 3 | PROGRESS: drt_violations improved 57.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 15.8 | drt_violations best 122 last 122 rows 19 | before-window best 112479, window best 122 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 68.2 | last meaningful line 5.4 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 27.6 | drt_violations best 24303 last 24303 rows 2 | before-window best 105159, window best 24303 | PROGRESS: drt_violations improved 76.9 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 27.4 | drt_violations best 24310 last 24310 rows 2 | before-window best 104899, window best 24310 | PROGRESS: drt_violations improved 76.8 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 30.3 | drt_violations best 159184 last 159184 rows 3 | before-window best 326620, window best 159184 | PROGRESS: drt_violations improved 51.3 % in window |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 30.3 | drt_violations best 9099 last 9099 rows 3 | before-window best 84494, window best 9099 | PROGRESS: drt_violations improved 89.2 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 6.6 | last meaningful line 0.3 h ago (9315/9315 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 15.2 | drt_violations best 5109 last 5109 rows 14 | before-window best 14399, window best 5109 | PROGRESS: drt_violations improved 64.5 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 27.3 | drt_violations best 12869 last 12869 rows 11 | before-window best 23486, window best 12869 | PROGRESS: drt_violations improved 45.2 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 15.6 | drt_violations best 21920 last 21920 rows 2 | before-window best 125872, window best 21920 | PROGRESS: drt_violations improved 82.6 % in window |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 7.1 | last meaningful line 0.0 h ago (8250/8250 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'UNSIGNABLE': 2, 'GRT-LABEL': 11, 'YOUNG': 66, 'NO-DATA': 13, 'KEEP': 6, 'PROGRESS': 42}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 34.6 | last meaningful line 14.7 h ago (287/1362 lines) | NO-PROGRESS: no new non-iteration log line for 14.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 18.4 | last meaningful line 6.5 h ago (1293/2330 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 11.6 | drt_violations best 4 last 4 rows 48 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 18.8 | last meaningful line 7.3 h ago (1291/2322 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 78.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 22.4 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 72.2 | last meaningful line 59.8 h ago (281/1376 lines) | NO-PROGRESS: no new non-iteration log line for 59.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 72.1 | last meaningful line 59.0 h ago (282/1365 lines) | NO-PROGRESS: no new non-iteration log line for 59.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 75.2 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | tt_setup_repair | 7.6 | repair_Viol best 854 last 854 rows 13 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -357.95 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 75.1 | last meaningful line 21.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 23.5 | grt rounds 8 overflow 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 -> 35:875 -> 40:883 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:48811 -> 10:38990 | GRT-LABEL: DESIGN-FAIL: overflow 38990 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 18.6 | grt rounds 4 overflow 5:123680 -> 10:6541 -> 15:2625 -> 20:1905 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 21.9 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: overflow 46252 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 21.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 16.5 | grt rounds 2 overflow 5:62390 -> 10:62948 | GRT-LABEL: DESIGN-FAIL: overflow 62948 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 20.1 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 8.5 | grt rounds 2 overflow 5:87007 -> 10:45784 | GRT-LABEL: DESIGN-FAIL: overflow 45784 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | 5_1_grt | 8.0 | grt rounds 2 overflow 5:72555 -> 10:38219 | GRT-LABEL: DESIGN-FAIL: overflow 38219 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 16.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_2_route | 20.7 | drt_violations best 14256 last 14256 rows 4 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-337296 | serdes__t1 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (296/1307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (5711/5711 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | pregrt_ff_hold | 5.0 | repair_TNS best 1.74957e+06 last 1.74957e+06 rows 190 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 24.5 | last meaningful line -0.0 h ago (953/953 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | abstract_exact | 15.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | hat_gate_after_FF | 5.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 11.9 | drt_violations best 1 last 1 rows 49 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc13 | eco2-base-3072635 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | eco2-base-793727 | eco2-base | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3695846-28745 | 3695846 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3778706-20387 | 3778706 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3798537-4475 | 3798537 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 6_report | 12.2 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | eco2-base-2423591 | eco2-base | signoff | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | ot-rb-2686068-0-digest | ot-rb-2686068-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-3586570-11530 | 3586570 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | so_1874301_pg_20961 | so_1874301_pg_20961 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t10_9 | tiles_tiles_r23_T_t10_9 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_1 | tiles_tiles_r23_T_t12_1 | drt | 1.2 | last meaningful line 0.0 h ago (836/836 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_1 | tiles_tiles_r23_T_t16_1 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_8 | tiles_tiles_r23_T_t17_8 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_1 | tiles_tiles_r23_T_t26_1 | drt | 0.3 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_1 | tiles_tiles_r23_T_t3_1 | drt | 0.2 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_9 | tiles_tiles_r23_T_t4_9 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t6_1 | tiles_tiles_r23_T_t6_1 | drt | 0.0 | last meaningful line 0.0 h ago (428/428 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 13.9 | drt_violations best 4725 last 4725 rows 4 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 18.8 | last meaningful line 1.8 h ago (1288/2314 lines) | YOUNG: evidence 2.4 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 21.9 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | postcts_gate_TT | 22.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 21.8 | drt_violations best 31405 last 31405 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 5_1_grt | 12.0 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 68.4 |  | NO-DATA: no log found |  |
| epyc7 | so_967594_pg_67613 | so_967594_pg_67613 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 11.5 | repair_Remaining best 20482 last 20482 rows 222 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-955066 | col_h9_r0_p5__t1 | 5_1_grt | 4.5 | last meaningful line 3.7 h ago (1287/2332 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | hat_gate_after_FF | 22.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 19.4 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 19.4 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 4.4 | drt_violations best 209909 last 209909 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 22.0 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 21.9 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1037414 | col_h9_r2__t1 | 5_2_route | 4.4 | drt_violations best 23810 last 23810 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (3492/3524 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1062119 | col_h9_r2__t1 | 5_2_route | 4.4 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1019732 | col_h9_r2__t1 | 5_2_route | 4.5 | drt_violations best 62762 last 62762 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 4.6 | last meaningful line 2.0 h ago (278/1287 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 21.6 | last meaningful line 0.5 h ago (281/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | postcts_gate_TT | 12.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | postcts_gate_TT | 11.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-198560-8538 | 198560 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_2_route | 19.6 | drt_violations best 21351 last 21351 rows 3 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 19.4 | last meaningful line 1.0 h ago (1292/2323 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 28.9 | drt_violations best 179018 last 179018 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 16.5 | last meaningful line 0.0 h ago (1178/1178 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 14693 last 14693 rows 6 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-421087 | col_h9_r2__t1 | 5_2_route | 4.6 | drt_violations best 360 last 360 rows 14 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 10.7 | last meaningful line 0.5 h ago (278/1286 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_2_route | 6.9 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | eco2-base-3809808 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | hat_gate_before_FF | 25.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | hat_gate_after_TT | 25.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 29.8 | drt_violations best 120026 last 120026 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 25.1 | last meaningful line 0.7 h ago (1300/1301 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 25.2 | drt_violations best 295045 last 295045 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_1_grt | 15.6 | last meaningful line 0.0 h ago (3543/3549 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | hat_gate_before_TT | 15.8 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 6_report | 30.8 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 5_2_route | 18.8 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | 5_2_route | 9.8 | drt_violations best 7271 last 7271 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 87.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-1850368 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 11.5 | drt_violations best 18588 last 18588 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 9.8 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | hat_gate_before_FF | 10.0 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 5_2_route | 11.8 | drt_violations best 89059 last 89059 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | so_1265694_pg_75348 | so_1265694_pg_75348 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_3357457_ff_17435 | so_3357457_ff_17435 | signoff | 0.1 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc10 | so_3357457_tt_17435 | so_3357457_tt_17435 | signoff | 0.1 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 28.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 12.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 30.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 15.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 23.6 | drt_violations best 8145 last 8145 rows 14 | before-window best 188235, window best 8145 | PROGRESS: drt_violations improved 95.7 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 26.5 | drt_violations best 6692 last 6692 rows 16 | before-window best 23509, window best 6692 | PROGRESS: drt_violations improved 71.5 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 33.2 | drt_violations best 7533 last 7533 rows 13 | before-window best 164333, window best 7533 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 26.3 | drt_violations best 218 last 218 rows 23 | before-window best 342227, window best 218 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 24.4 | drt_violations best 2767 last 2966 rows 19 | before-window best 9808, window best 2767 | PROGRESS: drt_violations improved 71.8 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 35.6 | drt_violations best 94 last 94 rows 42 | before-window best 109, window best 94 | PROGRESS: drt_violations improved 13.8 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 17.9 | drt_violations best 11 last 11 rows 30 | before-window best 1600, window best 11 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 22.3 | drt_violations best 17499 last 17499 rows 8 | before-window best 189376, window best 17499 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 22.3 | drt_violations best 17499 last 17499 rows 8 | before-window best 189376, window best 17499 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | tt_setup_repair_grt | 12.0 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 14.1 | drt_violations best 699 last 699 rows 5 | before-window best 161219, window best 699 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 22.2 | drt_violations best 62331 last 62331 rows 2 | before-window best 189376, window best 62331 | PROGRESS: drt_violations improved 67.1 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 21.8 | drt_violations best 13194 last 13194 rows 9 | before-window best 193428, window best 13194 | PROGRESS: drt_violations improved 93.2 % in window |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 21.8 | drt_violations best 378080 last 378080 rows 1 | before-window best 378080, window best 378080 | PROGRESS: drt_violations: active iteration at 321752 < best completed total 378080 (in-ite |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 20.3 | drt_violations best 30 last 30 rows 15 | before-window best 239535, window best 30 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 21.4 | drt_violations best 185879 last 185879 rows 1 | before-window best 185879, window best 185879 | PROGRESS: drt_violations: active iteration at 149299 < best completed total 185879 (in-ite |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 19.5 | drt_violations best 6780 last 6780 rows 12 | before-window best 43421, window best 6780 | PROGRESS: drt_violations improved 84.4 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 16.9 | repair_TNS best 7831.65 last 7831.65 rows 87 | before-window best 37879.4, window best 7831.65 | PROGRESS: repair_TNS improved 79.3 % in window |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 13.0 | repair_TNS best 14293 last 14293 rows 40 | before-window best 31497.4, window best 14293 | PROGRESS: repair_TNS improved 54.6 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 30.9 | repair_Remaining best 133956 last 133956 rows 296 | before-window best 428956, window best 133956 | PROGRESS: repair_Remaining improved 68.8 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 30.9 | repair_TNS best 17723.7 last 17723.7 rows 14 | before-window best 20173.2, window best 17723.7 | PROGRESS: repair_TNS improved 12.1 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 21.6 | drt_violations best 6452 last 6452 rows 12 | before-window best 109727, window best 6452 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 22.0 | drt_violations best 39913 last 39913 rows 2 | before-window best 166341, window best 39913 | PROGRESS: drt_violations improved 76.0 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 22.0 | drt_violations best 39913 last 39913 rows 2 | before-window best 166341, window best 39913 | PROGRESS: drt_violations improved 76.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 22.0 | drt_violations best 4377 last 4377 rows 14 | before-window best 176451, window best 4377 | PROGRESS: drt_violations improved 97.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 22.6 | drt_violations best 17836 last 17836 rows 7 | before-window best 186938, window best 17836 | PROGRESS: drt_violations improved 90.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 26.2 | drt_violations best 5115 last 5115 rows 16 | before-window best 16309, window best 5115 | PROGRESS: drt_violations improved 68.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 22.6 | drt_violations best 10500 last 10500 rows 12 | before-window best 180234, window best 10500 | PROGRESS: drt_violations improved 94.2 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 30.5 | drt_violations best 3 last 3 rows 51 | before-window best 7, window best 3 | PROGRESS: drt_violations improved 57.1 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 16.3 | drt_violations best 93 last 93 rows 21 | before-window best 112479, window best 93 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 68.7 | last meaningful line 5.9 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 30.9 | drt_violations best 119753 last 119753 rows 1 | before-window best 119753, window best 119753 | PROGRESS: drt_violations: active iteration at 76966 < best completed total 119753 (in-iter |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 28.1 | drt_violations best 6798 last 6798 rows 4 | before-window best 105159, window best 6798 | PROGRESS: drt_violations improved 93.5 % in window |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 27.9 | drt_violations best 17152 last 17152 rows 3 | before-window best 104899, window best 17152 | PROGRESS: drt_violations improved 83.6 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 30.8 | drt_violations best 159184 last 159184 rows 3 | before-window best 326620, window best 159184 | PROGRESS: drt_violations improved 51.3 % in window |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | tt_setup_repair_grt | 30.9 | repair_Violations best 0 last 0 rows 42 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 7.1 | last meaningful line 0.3 h ago (9342/9342 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | tt_setup_repair | 4.2 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 27.8 | drt_violations best 331169 last 331169 rows 1 | before-window best 331169, window best 331169 | PROGRESS: drt_violations: active iteration at 151563 < best completed total 331169 (in-ite |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 15.7 | drt_violations best 4239 last 4239 rows 16 | before-window best 12760, window best 4239 | PROGRESS: drt_violations improved 66.8 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 27.8 | drt_violations best 12869 last 12869 rows 11 | before-window best 20157, window best 12869 | PROGRESS: drt_violations improved 36.2 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 16.1 | drt_violations best 15523 last 15523 rows 3 | before-window best 125872, window best 15523 | PROGRESS: drt_violations improved 87.7 % in window |  |

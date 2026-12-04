# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 20, 'YOUNG': 132, 'NO-DATA': 9, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 45}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 29.1 | last meaningful line 9.2 h ago (287/1342 lines) | NO-PROGRESS: no new non-iteration log line for 9.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 25.4 | last meaningful line 13.0 h ago (1293/2338 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 25.4 | last meaningful line 11.2 h ago (1293/2338 lines) | NO-PROGRESS: no new non-iteration log line for 11.2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 73.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 66.7 | last meaningful line 55.4 h ago (281/1374 lines) | NO-PROGRESS: no new non-iteration log line for 55.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 66.6 | last meaningful line 54.6 h ago (282/1363 lines) | NO-PROGRESS: no new non-iteration log line for 54.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 69.7 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 69.6 | last meaningful line 20.9 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 15.1 | grt rounds 3 overflow 5:123627 -> 10:3805 -> 15:1337 | GRT-LABEL: DESIGN-FAIL: overflow 3805 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 18.0 | grt rounds 6 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 18.0 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 12.9 | grt rounds 2 overflow 5:115179 -> 10:3803 | GRT-LABEL: DESIGN-FAIL: overflow 3803 at round 10 > 1000 |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 6.8 | grt rounds 2 overflow 5:13843 -> 10:4011 | GRT-LABEL: DESIGN-FAIL: overflow 4011 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 13.6 | grt rounds 3 overflow 5:125823 -> 10:5751 -> 15:2393 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 16.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 76.7 | grt rounds 10 overflow 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 -> 50:4198 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 16.4 | grt rounds 4 overflow 5:29888 -> 10:17931 -> 15:12051 -> 20:11421 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 16.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 16.9 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 18.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:3981 -> 10:1004 | GRT-LABEL: DESIGN-FAIL: overflow 1004 at round 10 > 1000 |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | 5_1_grt | 10.8 | grt rounds 4 overflow 5:134769 -> 10:8576 -> 15:6696 -> 20:6590 | GRT-LABEL: DESIGN-FAIL: overflow 8576 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 16.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 16.0 | grt rounds 2 overflow 5:61471 -> 10:43444 | GRT-LABEL: DESIGN-FAIL: overflow 43444 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 25.4 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 6.8 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: overflow 7255 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 10.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2607667 | cbx_q10 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5460/5460 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 18.3 | drt_violations best 30484 last 30484 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 22.1 | drt_violations best 132692 last 132692 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 15.2 | repair_Remaining best 85967 last 85967 rows 228 | YOUNG: evidence 3.2 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 20.7 | drt_violations best 261858 last 261858 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 5_2_route | 15.1 | drt_violations best 104714 last 104714 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_2_route | 15.1 | drt_violations best 99593 last 99593 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 18.1 | drt_violations best 188235 last 188235 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 6_report | 20.9 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | generate_abstract | 21.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-1405994 | slw_hc2 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-fin-2766480 | eco2-fin | 6_report | 0.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (1299/1696 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 19.0 | last meaningful line 0.5 h ago (1291/2304 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 20.8 | drt_violations best 342227 last 342227 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_2_route | 15.1 | drt_violations best 99593 last 99593 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 5_2_route | 15.1 | last meaningful line -0.0 h ago (1153/1153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 10.4 | drt_violations best 15523 last 15523 rows 3 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | generate_abstract | 24.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1968505 | sle_hc0 | postplace_setup | 1.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | postcts_gate_FF | 6.4 | last meaningful line 0.1 h ago (1035/1035 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | abstract_exact | 13.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1019601-2359 | 1019601 | extract | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-238844-8001 | 238844 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 6_report | 6.5 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_2_route | 6.5 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | 5_2_route | 5.0 | drt_violations best 32396 last 32396 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 16.8 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 16.8 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_2_route | 10.1 | last meaningful line 0.3 h ago (1288/1289 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | postcts_gate_FF | 6.8 | last meaningful line 0.0 h ago (3049/3049 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 6.7 | last meaningful line 0.7 h ago (308/1315 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | hat_gate_before_FF | 6.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_2_route | 6.9 | drt_violations best 9289 last 9289 rows 3 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 6.1 | drt_violations best 4 last 4 rows 41 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | generate_abstract | 6.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | 5_2_route | 4.8 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | 5_2_route | 5.5 | drt_violations best 71049 last 71049 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 4.3 | repair_TNS best 30810.9 last 30810.9 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_24 | tiles_tiles_r23_T_t11_24 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_17 | tiles_tiles_r23_T_t12_17 | drt | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_17 | tiles_tiles_r23_T_t17_17 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t17_19 | tiles_tiles_r23_T_t17_19 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_24 | tiles_tiles_r23_T_t28_24 | drt | 0.4 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_17 | tiles_tiles_r23_T_t4_17 | drt | 0.2 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_14 | tiles_tiles_r23_T_t5_14 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_22 | tiles_tiles_r23_T_t5_22 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 8.4 | last meaningful line 0.1 h ago (283/284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 8.9 | last meaningful line 0.3 h ago (283/284 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 8.7 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 13.4 | last meaningful line 0.3 h ago (1290/2295 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 13.6 | last meaningful line 3.2 h ago (1287/2323 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 16.6 | last meaningful line 2.0 h ago (1287/2330 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 17.1 | last meaningful line 0.1 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 16.5 | last meaningful line 0.0 h ago (1153/1153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 16.7 | drt_violations best 102564 last 102564 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 16.9 | last meaningful line 1.0 h ago (1286/1287 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 16.6 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 61651 last 61651 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 28021 last 28021 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | pregrt_ff_hold | 12.5 | repair_TNS best 9750.82 last 9750.82 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 16.6 | last meaningful line 1.3 h ago (280/281 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 16.2 | last meaningful line 0.8 h ago (298/299 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 63.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3676222-20755 | 3676222 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_480185_ff_44648 | so_480185_ff_44648 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_480185_tt_44648 | so_480185_tt_44648 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 16.1 | last meaningful line 0.2 h ago (1287/1288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 16.5 | last meaningful line 0.2 h ago (1283/1284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 16.5 | last meaningful line 0.2 h ago (1283/1284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 123184 last 123184 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | 5_1_grt | 16.3 | last meaningful line 4.7 h ago (1287/2338 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 16.4 | drt_violations best 55202 last 55202 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | hat_gate_before_TT | 13.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | tt_setup_measure_grt | 13.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | postcts_gate_TT | 14.0 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 17.3 | last meaningful line 0.2 h ago (1296/1297 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 16.5 | last meaningful line 0.2 h ago (1288/1289 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | postcts_gate_FF | 16.5 | last meaningful line -0.0 h ago (2628/2628 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | postcts_gate_FF | 16.4 | last meaningful line -0.0 h ago (2579/2579 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 16.4 | drt_violations best 101422 last 101422 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 14644 last 14644 rows 3 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 13843 last 13843 rows 396 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 16.4 | drt_violations best 17127 last 17127 rows 3 | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 7069 last 7069 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 6.0 | last meaningful line 0.7 h ago (320/1325 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | 5_1_grt | 14.0 | last meaningful line 1.3 h ago (278/1286 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 16.1 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 6.5 | repair_TNS best 273.725 last 273.725 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 2.2 | last meaningful line 2.1 h ago (2/2 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | 5_1_grt | 14.1 | last meaningful line 0.2 h ago (2321/3458 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 13.9 | last meaningful line 2.8 h ago (1289/2321 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 23.4 | last meaningful line 2.3 h ago (1288/2310 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 21.0 | drt_violations best 119753 last 119753 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 11.0 | last meaningful line 1.7 h ago (1287/2314 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 14.0 | last meaningful line 0.1 h ago (1281/1281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 17.1 | last meaningful line 0.2 h ago (1296/1297 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 17.1 | drt_violations best 180234 last 180234 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-coll_ft__cla4a25d77-2420592 | coll_ft | 5_2_route | 1.7 | last meaningful line 0.1 h ago (259/260 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (300/1305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 14.6 | last meaningful line 1.8 h ago (284/1293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | pregrt_ff_hold | 3.0 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 5_1_grt | 5.3 | repair_Remaining best 228646 last 228646 rows 24 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_2_route | 10.8 | drt_violations best 15684 last 15684 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 10.8 | drt_violations best 112479 last 112479 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 19.6 | last meaningful line 3.3 h ago (1288/2307 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 19.7 | last meaningful line 1.3 h ago (1288/2296 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 19.7 | last meaningful line 1.0 h ago (1287/2296 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | postcts_gate_FF | 24.3 | last meaningful line -0.0 h ago (60806/60806 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 25.4 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 19.6 | last meaningful line 0.2 h ago (2344/2400 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 19.7 | grt_hold_TNS best 17573.8 last 17573.8 rows 6 | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 19.7 | last meaningful line 0.1 h ago (1162/1162 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 62865.2 last 62865.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 22.6 | last meaningful line 0.5 h ago (1294/1295 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 22.4 | last meaningful line 0.5 h ago (1294/1295 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 17.0 | drt_violations best 23810 last 23810 rows 2 | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 22.8 | last meaningful line 1.5 h ago (282/1289 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 25.3 | drt_violations best 84494 last 84494 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | postcts_gate_FF | 13.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | postcts_gate_TT | 4.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (3933/3933 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 81.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 3.1 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | otc-1478750-32752 | 1478750 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | otc-152540-4070 | 152540 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | postcts_gate_FF | 6.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 22.3 | last meaningful line 0.2 h ago (1293/1294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1946368 | serdes__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 10.6 | last meaningful line 0.5 h ago (304/305 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 4.5 | last meaningful line 0.2 h ago (9343/9343 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | postcts_gate_FF | 6.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 4.6 | last meaningful line 0.5 h ago (7196/7196 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 9.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 24.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 23.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 6.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 24.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 10.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 18.1 | drt_violations best 60 last 60 rows 55 | before-window best 139139, window best 60 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 20.6 | repair_TNS best 16264.8 last 16264.8 rows 12 | before-window best 17843.1, window best 16264.8 | PROGRESS: repair_TNS improved 8.8 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 19.8 | drt_violations best 4422 last 4422 rows 12 | before-window best 168754, window best 4422 | PROGRESS: drt_violations improved 97.4 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 21.0 | drt_violations best 19953 last 19953 rows 5 | before-window best 188235, window best 19953 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 18.0 | drt_violations best 16309 last 16309 rows 5 | before-window best 193428, window best 16309 | PROGRESS: drt_violations improved 91.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 27.7 | drt_violations best 164333 last 164333 rows 2 | before-window best 484697, window best 164333 | PROGRESS: drt_violations improved 66.1 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 18.9 | drt_violations best 8534 last 8534 rows 10 | before-window best 167306, window best 8534 | PROGRESS: drt_violations improved 94.9 % in window |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 18.9 | drt_violations best 18917 last 18917 rows 8 | before-window best 245148, window best 18917 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 30.1 | drt_violations best 109 last 133 rows 34 | before-window best 166, window best 109 | PROGRESS: drt_violations improved 34.3 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 12.4 | drt_violations best 1141 last 1141 rows 14 | before-window best 112479, window best 1141 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 110 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 16.6 | repair_TNS best 37059.6 last 37059.6 rows 13 | before-window best 40401.6, window best 37059.6 | PROGRESS: repair_TNS improved 8.3 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 59375 last 59375 rows 1 | before-window best 59375, window best 59375 | PROGRESS: drt_violations: active iteration at 37650 < best completed total 59375 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 1267 last 1267 rows 5 | before-window best 108925, window best 1267 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 186 last 186 rows 14 | before-window best 61651, window best 186 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 62762 last 62762 rows 1 | before-window best 62762, window best 62762 | PROGRESS: drt_violations: active iteration at 40509 < best completed total 62762 (in-itera |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 15.1 | drt_violations best 69438 last 69438 rows 2 | before-window best 239535, window best 69438 | PROGRESS: drt_violations improved 71.0 % in window |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 6.8 | last meaningful line 0.8 h ago (16075/16075 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 14.3 | drt_violations best 35558 last 35558 rows 3 | before-window best 109995, window best 35558 | PROGRESS: drt_violations improved 67.7 % in window |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 11.8 | last meaningful line 0.1 h ago (373/373 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 114 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 7.7 | repair_TNS best 3521.39 last 3521.39 rows 36 | before-window best 15775.1, window best 3521.39 | PROGRESS: repair_TNS improved 77.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | tt_setup_repair_grt | 17.1 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 16.3 | drt_violations best 1967 last 1967 rows 6 | before-window best 113843, window best 1967 | PROGRESS: drt_violations improved 98.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 16.1 | drt_violations best 14414 last 14414 rows 3 | before-window best 104956, window best 14414 | PROGRESS: drt_violations improved 86.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 16.4 | drt_violations best 14414 last 14414 rows 3 | before-window best 104956, window best 14414 | PROGRESS: drt_violations improved 86.3 % in window |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | pregrt_ff_hold | 6.0 | repair_Violations best 1547 last 1638 rows 151 | before-window best 68588, window best 1547 | PROGRESS: repair_Violations improved 97.7 % in window |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 14.1 | drt_violations best 5885 last 5885 rows 9 | before-window best 115412, window best 5885 | PROGRESS: drt_violations improved 94.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 30.3 | drt_violations best 327 last 640 rows 28 | before-window best 374, window best 327 | PROGRESS: drt_violations improved 12.6 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 16.5 | drt_violations best 51781 last 51781 rows 2 | before-window best 176451, window best 51781 | PROGRESS: drt_violations improved 70.7 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 20.7 | drt_violations best 14976 last 14976 rows 6 | before-window best 193428, window best 14976 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 208 last 256 rows 27 | before-window best 104956, window best 208 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | pregrt_ff_hold | 5.2 | repair_TNS best 0 last 0 rows 71 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 11.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | tt_setup_repair | 2.5 | repair_TNS best 0 last 0 rows 316 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 25.0 | drt_violations best 7 last 7 rows 45 | before-window best 56, window best 7 | PROGRESS: drt_violations improved 87.5 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 63.2 | last meaningful line 0.4 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 19.7 | drt_violations best 139 last 139 rows 17 | before-window best 113458, window best 139 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 25.3 | drt_violations best 326620 last 326620 rows 1 | before-window best 326620, window best 326620 | PROGRESS: drt_violations: active iteration at 244042 < best completed total 326620 (in-ite |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 25.2 | drt_violations best 0 last 0 rows 12 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 6.3 | last meaningful line 5.3 h ago (1287/2323 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 10.5 | drt_violations best 16605 last 16605 rows 4 | before-window best 274114, window best 16605 | PROGRESS: drt_violations improved 93.9 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 10.2 | drt_violations best 11942 last 11942 rows 7 | before-window best 186573, window best 11942 | PROGRESS: drt_violations improved 93.6 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 22.3 | drt_violations best 20157 last 20157 rows 5 | before-window best 189376, window best 20157 | PROGRESS: drt_violations improved 89.4 % in window |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 66.7 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

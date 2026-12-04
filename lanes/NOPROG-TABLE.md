# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-LABEL': 22, 'YOUNG': 112, 'NO-DATA': 17, 'KEEP': 5, 'EXCLUDED': 1, 'PROGRESS': 43}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 30.1 | last meaningful line 10.2 h ago (287/1346 lines) | NO-PROGRESS: no new non-iteration log line for 10.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 12.7 | repair_Viol best 157 last 157 rows 137 | before-window best 157, window best 157 | NO-PROGRESS: repair_Viol best 157 vs 157 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REP-KV2 decides; never  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 26.4 | last meaningful line 14.0 h ago (1293/2339 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 26.4 | last meaningful line 12.2 h ago (1293/2340 lines) | NO-PROGRESS: no new non-iteration log line for 12.2 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 74.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 7.3 | last meaningful line 6.3 h ago (1287/2326 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 67.7 | last meaningful line 56.2 h ago (281/1374 lines) | NO-PROGRESS: no new non-iteration log line for 56.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 67.6 | last meaningful line 55.4 h ago (282/1363 lines) | NO-PROGRESS: no new non-iteration log line for 55.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 70.7 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 70.6 | last meaningful line 21.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 5_1_grt | 16.1 | grt rounds 4 overflow 5:123627 -> 10:3805 -> 15:1337 -> 20:980 | GRT-LABEL: DESIGN-FAIL: overflow 3805 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 19.0 | grt rounds 6 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 -> 25:2153 -> 30:1079 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 19.0 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 5_1_grt | 13.9 | grt rounds 3 overflow 5:115179 -> 10:3803 -> 15:1004 | GRT-LABEL: DESIGN-FAIL: overflow 3803 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:24995 -> 10:23982 | GRT-LABEL: DESIGN-FAIL: overflow 23982 at round 10 > 1000 |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 5_1_grt | 7.8 | grt rounds 2 overflow 5:13843 -> 10:4011 | GRT-LABEL: DESIGN-FAIL: overflow 4011 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 5_1_grt | 14.6 | grt rounds 3 overflow 5:125823 -> 10:5751 -> 15:2393 | GRT-LABEL: DESIGN-FAIL: overflow 5751 at round 10 > 1000 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:123680 -> 10:6541 | GRT-LABEL: DESIGN-FAIL: overflow 6541 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 17.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 77.7 | grt rounds 10 overflow 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 -> 50:4198 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 5_1_grt | 17.4 | grt rounds 5 overflow 5:29888 -> 10:17931 -> 15:12051 -> 20:11421 -> 25:13648 | GRT-LABEL: DESIGN-FAIL: overflow 17931 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 17.1 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 17.9 | grt rounds 2 overflow 5:72008 -> 10:49432 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 19.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:3981 -> 10:1004 | GRT-LABEL: DESIGN-FAIL: overflow 1004 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 17.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi-2689524 | kv3_hgi | 5_1_grt | 2.4 | grt rounds 2 overflow 5:21943 -> 10:16098 | GRT-LABEL: DESIGN-FAIL: overflow 16098 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 15.6 | grt rounds 2 overflow 5:64283 -> 10:43399 | GRT-LABEL: DESIGN-FAIL: overflow 43399 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 11.3 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 26.4 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 5_1_grt | 7.8 | grt rounds 2 overflow 5:22286 -> 10:7255 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2607667 | cbx_q10 | pregrt_ff_hold | 1.2 | repair_TNS best 435.627 last 435.627 rows 97 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | merged_gds_drc | 19.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_2_route | 23.1 | drt_violations best 21330 last 21330 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | postcts_gate_FF | 16.2 | last meaningful line 0.0 h ago (732/732 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_2_route | 21.7 | drt_violations best 75624 last 75624 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | 5_2_route | 16.1 | drt_violations best 104714 last 104714 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_2_route | 16.1 | drt_violations best 22967 last 22967 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 19.1 | drt_violations best 47067 last 47067 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | abstract_exact | 21.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_3586997_ff_32897 | so_3586997_ff_32897 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3586997_tt_32897 | so_3586997_tt_32897 | merged_gds_drc | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3587585_ff_1398 | so_3587585_ff_1398 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3587585_tt_1398 | so_3587585_tt_1398 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-4128682 | cbx_q10 | 5_2_route | 4.8 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 20.0 | last meaningful line 1.5 h ago (1291/2315 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 21.8 | drt_violations best 84604 last 84604 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_2_route | 16.1 | drt_violations best 99593 last 99593 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | 5_2_route | 16.1 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (9793/9793 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_2_route | 11.4 | drt_violations best 1862 last 1862 rows 10 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | 5_2_route | 7.4 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 7.4 | drt_violations best 131861 last 131861 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | 5_2_route | 7.4 | drt_violations best 132210 last 132210 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-238844-8001 | 238844 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc13 | so_3206013_pg_49271 | so_3206013_pg_49271 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3872058_ff_89914 | so_3872058_ff_89914 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | so_3872058_tt_89914 | so_3872058_tt_89914 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 5_2_route | 7.5 | drt_violations best 124781 last 124781 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551-2233620 | cbx_q10 | 5_2_route | 6.0 | drt_violations best 2725 last 2725 rows 3 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 17.8 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 17.8 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | 5_2_route | 11.1 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | 5_2_route | 7.8 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (1044/1050 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 5_3_fillcell | 7.9 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | 5_2_route | 7.1 | drt_violations best 4 last 4 rows 43 | YOUNG: evidence 7.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 5_1_grt | 7.5 | last meaningful line 0.2 h ago (303/1308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clb036e152-2679040 | slw_st_a_v1 | 5_2_route | 5.8 | drt_violations best 88408 last 88408 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-881330 | slw_st_a_v1 | 5_2_route | 6.5 | drt_violations best 71049 last 71049 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | so_1356369_pg_13256 | so_1356369_pg_13256 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | so_2677507_ff_80888 | so_2677507_ff_80888 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_2677507_tt_80888 | so_2677507_tt_80888 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | tiles_tiles_r23_T_t10_17 | tiles_tiles_r23_T_t10_17 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t10_22 | tiles_tiles_r23_T_t10_22 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_14 | tiles_tiles_r23_T_t11_14 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t11_7 | tiles_tiles_r23_T_t11_7 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_7 | tiles_tiles_r23_T_t21_7 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_10 | tiles_tiles_r23_T_t27_10 | drt | 0.2 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_14 | tiles_tiles_r23_T_t28_14 | drt | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t28_7 | tiles_tiles_r23_T_t28_7 | drt | 0.2 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_2_route | 9.4 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_2_route | 9.9 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_2_route | 9.7 | last meaningful line 0.3 h ago (283/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 14.6 | last meaningful line 4.2 h ago (1287/2331 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 18.1 | last meaningful line 0.6 h ago (1178/1178 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_2_route | 17.5 | last meaningful line 0.3 h ago (1293/1294 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_2_route | 17.7 | drt_violations best 102564 last 102564 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 17.9 | last meaningful line 0.8 h ago (1290/1291 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | pregrt_ff_hold | 13.5 | repair_TNS best 51953.4 last 51953.4 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_2_route | 17.6 | last meaningful line 0.8 h ago (284/285 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 17.2 | last meaningful line 1.8 h ago (298/299 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 64.1 |  | NO-DATA: no log found |  |
| epyc7 | so_480185_pg_44648 | so_480185_pg_44648 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_2_route | 17.1 | last meaningful line 0.1 h ago (1295/1296 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_2_route | 17.5 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_2_route | 17.5 | last meaningful line 0.2 h ago (1289/1290 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_1_grt | 18.1 | last meaningful line 0.2 h ago (1287/2291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_2_route | 17.4 | drt_violations best 7701 last 7701 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_1_grt | 14.9 | last meaningful line 0.0 h ago (3494/3558 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | postcts_gate_TT | 14.9 | last meaningful line 0.1 h ago (41995/41995 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_2_route | 18.3 | drt_violations best 104238 last 104238 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | 5_2_route | 17.5 | last meaningful line 0.2 h ago (1296/1297 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 17.5 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 17.4 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_2_route | 17.4 | drt_violations best 101422 last 101422 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 6532.61 last 6532.61 rows 942 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 7.0 | last meaningful line 1.7 h ago (320/1328 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | pregrt_ff_hold | 17.1 | repair_TNS best 312125 last 312125 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | otc-3492356-3497 | 3492356 | signoff | 3.2 | last meaningful line 3.1 h ago (2/2 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | postcts_gate_FF | 15.1 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_1_grt | 14.9 | last meaningful line 3.8 h ago (1289/2330 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | hat_gate_after_FF | 24.4 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_2_route | 22.0 | drt_violations best 119753 last 119753 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 5_1_grt | 12.0 | last meaningful line 2.7 h ago (1287/2324 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 15.0 | last meaningful line 0.1 h ago (1292/1293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 18.1 | drt_violations best 186938 last 186938 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 18.1 | drt_violations best 41866 last 41866 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | 5_1_grt | 6.2 | last meaningful line 0.3 h ago (277/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_ft__cla4a25d77-2420592 | coll_ft | abstract_exact | 2.7 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 12.0 | last meaningful line 0.8 h ago (281/1289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | tt_setup_repair_grt | 17.0 | repair_Violations best 88 last 638 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (284/285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_2_route | 11.8 | drt_violations best 1327 last 1327 rows 9 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 11.8 | drt_violations best 16393 last 16393 rows 4 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 20.6 | last meaningful line 4.3 h ago (1288/2312 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | 5_1_grt | 20.7 | last meaningful line 2.3 h ago (1288/2301 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_1_grt | 20.7 | last meaningful line 0.2 h ago (2331/2544 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 25.3 | last meaningful line 0.1 h ago (1288/1288 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 26.4 | last meaningful line 0.5 h ago (1293/1294 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | postcts_gate_FF | 20.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 20.7 | last meaningful line 0.5 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 11.1 | repair_TNS best 62865.2 last 62865.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_2_route | 23.6 | drt_violations best 105159 last 105159 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_2_route | 23.4 | drt_violations best 104899 last 104899 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 23.8 | last meaningful line 2.5 h ago (282/1292 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_2_route | 26.3 | drt_violations best 84494 last 84494 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | postcts_gate_TT | 14.3 | last meaningful line 0.1 h ago (808/808 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | generate_abstract | 26.2 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2511657 | sle_st_a_v2 | postcts_gate_FF | 5.3 | last meaningful line 0.1 h ago (971/971 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (8698/8698 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 82.5 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-3790575 | eco2-base | signoff | 4.1 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | otc-152540-4070 | 152540 | signoff | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 5_2_route | 7.4 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | hat_gate_after_TT | 5.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 23.3 | last meaningful line 0.2 h ago (1299/1300 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | postcts_gate_FF | 67.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-1946368 | serdes__t1 | 3_4_place_resized | 1.6 | repair_Remaining best 60707 last 60707 rows 263 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 11.6 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (9706/9706 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (113642/113642 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3998553 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (7954/7954 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-83317 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 10.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 25.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 24.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 7.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 25.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 11.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_2_route | 19.3 | drt_violations best 1548 last 1605 rows 26 | before-window best 142831, window best 1548 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 20.8 | drt_violations best 2212 last 2212 rows 15 | before-window best 47222, window best 2212 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 22.0 | drt_violations best 17657 last 17657 rows 7 | before-window best 188235, window best 17657 | PROGRESS: drt_violations improved 90.6 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 19.0 | drt_violations best 13860 last 13860 rows 8 | before-window best 193428, window best 13860 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 28.7 | drt_violations best 113812 last 113812 rows 3 | before-window best 484697, window best 113812 | PROGRESS: drt_violations improved 76.5 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 19.9 | drt_violations best 5737 last 5737 rows 12 | before-window best 167306, window best 5737 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 31.1 | drt_violations best 101 last 101 rows 37 | before-window best 155, window best 101 | PROGRESS: drt_violations improved 34.8 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 13.4 | drt_violations best 93 last 93 rows 21 | before-window best 112479, window best 93 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | otc-125577-23884 | 125577 | pg_run | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 17.6 | grt_overflow best 0 last 888 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 17.6 | repair_TNS best 31091.7 last 31091.7 rows 11 | before-window best 33332.5, window best 31091.7 | PROGRESS: repair_TNS improved 6.7 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 17.6 | drt_violations best 59761 last 59761 rows 2 | before-window best 193428, window best 59761 | PROGRESS: drt_violations improved 69.1 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 59375 last 59375 rows 1 | before-window best 59375, window best 59375 | PROGRESS: drt_violations: active iteration at 29903 < best completed total 59375 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 165 last 184 rows 30 | before-window best 108925, window best 165 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 175 last 196 rows 42 | before-window best 61651, window best 175 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 61651 last 61651 rows 1 | before-window best 61651, window best 61651 | PROGRESS: drt_violations: active iteration at 40000 < best completed total 61651 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 17.0 | drt_violations best 62762 last 62762 rows 1 | before-window best 62762, window best 62762 | PROGRESS: drt_violations: active iteration at 32066 < best completed total 62762 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 2835 last 2835 rows 6 | before-window best 114035, window best 2835 | PROGRESS: drt_violations improved 97.5 % in window |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 16.1 | drt_violations best 69438 last 69438 rows 2 | before-window best 239535, window best 69438 | PROGRESS: drt_violations improved 71.0 % in window |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 7.8 | last meaningful line 0.0 h ago (16209/16209 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 15.3 | drt_violations best 18861 last 18861 rows 4 | before-window best 109995, window best 18861 | PROGRESS: drt_violations improved 82.9 % in window |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 12.8 | last meaningful line 0.0 h ago (430/430 lines) | PROGRESS: log still growing |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 8.7 | repair_TNS best 130.675 last 130.675 rows 73 | before-window best 15775.1, window best 130.675 | PROGRESS: repair_TNS improved 99.2 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 17.3 | drt_violations best 154 last 173 rows 25 | before-window best 113843, window best 154 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 17.4 | drt_violations best 501 last 501 rows 12 | before-window best 104956, window best 501 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 5_1_grt | 7.5 | repair_TNS best 0 last 0 rows 23 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 15.1 | drt_violations best 4145 last 4145 rows 15 | before-window best 115412, window best 4145 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 31.3 | drt_violations best 327 last 432 rows 30 | before-window best 372, window best 327 | PROGRESS: drt_violations improved 12.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 17.5 | drt_violations best 15692 last 15692 rows 4 | before-window best 176451, window best 15692 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 21.7 | drt_violations best 13860 last 13860 rows 8 | before-window best 193428, window best 13860 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-421087 | col_h9_r2__t1 | tt_setup_repair_grt | 0.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pve-1717115 | kv3_pve | pregrt_ff_hold | 3.5 | repair_TNS best 0 last 0 rows 62 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3454223 | ot_s81sl_leaf__t74 | 5_1_grt | 6.3 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 26.0 | drt_violations best 5 last 5 rows 47 | before-window best 44, window best 5 | PROGRESS: drt_violations improved 88.6 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 64.2 | last meaningful line 1.4 h ago (1520/1520 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 20.7 | repair_TNS best 14798.5 last 14798.5 rows 8 | before-window best 15802.2, window best 14798.5 | PROGRESS: repair_TNS improved 6.4 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 20.7 | drt_violations best 139 last 177 rows 35 | before-window best 113458, window best 139 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 18.0 | drt_violations best 14644 last 14644 rows 3 | before-window best 103214, window best 14644 | PROGRESS: drt_violations improved 85.8 % in window |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 26.3 | drt_violations best 326620 last 326620 rows 1 | before-window best 326620, window best 326620 | PROGRESS: drt_violations: active iteration at 211899 < best completed total 326620 (in-ite |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 11.5 | drt_violations best 7133 last 7133 rows 9 | before-window best 274114, window best 7133 | PROGRESS: drt_violations improved 97.4 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 11.2 | drt_violations best 11404 last 11404 rows 8 | before-window best 186573, window best 11404 | PROGRESS: drt_violations improved 93.9 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 23.3 | drt_violations best 17997 last 17997 rows 7 | before-window best 189376, window best 17997 | PROGRESS: drt_violations improved 90.5 % in window |  |

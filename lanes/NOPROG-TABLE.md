# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 20, 'NO-DATA': 30, 'YOUNG': 186, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 27}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 9.1 | drt_violations best 239535 last 239535 rows 1 | before-window best 239535, window best 239535 | NO-PROGRESS: drt_violations best 239535 vs 239535 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-SYSC decides; never  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 19.4 | last meaningful line 7.0 h ago (1293/2326 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 70.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 67.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-kv3_pv_v6n-1938063 | kv3_pv_v6n | tt_setup_repair | 5.0 | last meaningful line 0.0 h ago (85/85 lines) | UNSIGNABLE: tt_setup_repair.log latest setup WNS -419.69 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 60.7 | drt_violations best 4307 last 6739 rows 23 | before-window best 4307, window best 6739 | NO-PROGRESS: drt_violations best 6739 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 60.7 | last meaningful line 31.7 h ago (288/1376 lines) | NO-PROGRESS: no new non-iteration log line for 31.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 60.7 | last meaningful line 50.6 h ago (281/1372 lines) | NO-PROGRESS: no new non-iteration log line for 50.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 60.6 | last meaningful line 49.8 h ago (282/1361 lines) | NO-PROGRESS: no new non-iteration log line for 49.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 63.7 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 63.6 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 12.0 | grt rounds 4 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1167418 | kit | 5_1_grt | 3.7 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1169407 | kit | 5_1_grt | 3.7 | grt rounds 2 overflow 5:63767 -> 10:7946 | GRT-LABEL: DESIGN-FAIL: overflow 7946 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 12.4 | grt rounds 2 overflow 5:90440 -> 10:83207 | GRT-LABEL: DESIGN-FAIL: overflow 83207 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:25038 -> 10:24310 | GRT-LABEL: DESIGN-FAIL: overflow 24310 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 16.2 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:3736 -> 10:1315 | GRT-LABEL: DESIGN-FAIL: overflow 1315 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 10.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:61138 -> 10:1101 | GRT-LABEL: DESIGN-FAIL: overflow 1101 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: overflow 50273 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-base | kvsp-capcut3-base | 5_1_grt | 2.4 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-nocuts | kvsp-capcut3-nocuts | 5_1_grt | 2.4 | grt rounds 2 overflow 5:16796 -> 10:10700 | GRT-LABEL: DESIGN-FAIL: overflow 10700 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-noobs | kvsp-capcut3-noobs | 5_1_grt | 2.4 | grt rounds 2 overflow 5:21248 -> 10:15509 | GRT-LABEL: DESIGN-FAIL: overflow 15509 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-pgfin | kvsp-capcut3-pgfin | 5_1_grt | 2.4 | grt rounds 2 overflow 5:20382 -> 10:14909 | GRT-LABEL: DESIGN-FAIL: overflow 14909 at round 10 > 1000 |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 5_1_grt | 16.7 | grt rounds 4 overflow 5:111024 -> 10:2246 -> 15:1816 -> 20:1828 | GRT-LABEL: DESIGN-FAIL: overflow 2246 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 16.8 | grt rounds 2 overflow 5:60202 -> 10:37389 | GRT-LABEL: DESIGN-FAIL: overflow 37389 at round 10 > 1000 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 16.3 | grt rounds 4 overflow 5:1477 -> 10:1419 -> 15:1217 -> 20:1012 | GRT-LABEL: DESIGN-FAIL: overflow 1419 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | pregrt_ff_hold | 9.1 | repair_TNS best 205458 last 205458 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 12.1 | last meaningful line 0.1 h ago (1289/1290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | hold_after_tt | 12.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 16.1 | last meaningful line 1.3 h ago (1290/2309 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 9.2 | last meaningful line 1.0 h ago (1287/2316 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 14.7 | last meaningful line 0.0 h ago (3595/3595 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 14.6 | repair_TNS best 53382.3 last 53382.3 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 13.8 | drt_violations best 168754 last 168754 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_2_route | 14.9 | drt_violations best 19652 last 19652 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_1_grt | 12.1 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 15.0 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 12.0 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 12.0 | drt_violations best 92 last 102 rows 50 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 5_1_grt | 11.3 | last meaningful line 1.0 h ago (284/1291 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1136932 | kv3_pv_v2n | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (6798/6798 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1162188 | kv3_pv_v2n | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (6790/6791 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 12.0 | last meaningful line 0.5 h ago (284/1288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | hat_gate_before_TT | 12.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 23.1 | last meaningful line 3.2 h ago (287/1322 lines) | YOUNG: evidence 3.8 h < 6 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_2_route | 14.9 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_2_route | 15.0 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-985918-17257 | 985918 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 38289.2 last 38289.2 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 13.0 | last meaningful line 3.2 h ago (1287/2315 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 21.7 | last meaningful line 0.3 h ago (1297/1298 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 18.9 | last meaningful line 0.3 h ago (1291/1292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 14.9 | last meaningful line 1.5 h ago (1290/2307 lines) | YOUNG: evidence 1.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1520809 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.3 h ago (73/77 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 14.8 | last meaningful line 0.2 h ago (3817/3869 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_1_grt | 9.1 | last meaningful line 0.2 h ago (1282/2295 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 12.9 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_2_route | 11.4 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | 5_2_route | 11.4 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 12.9 | last meaningful line 0.5 h ago (314/315 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | hat_gate_before_TT | 4.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_2_route | 18.9 | drt_violations best 71640 last 71640 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_2_route | 14.3 | drt_violations best 8034 last 8034 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1528166 | sle_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7066/7066 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | 5_2_route | 7.0 | drt_violations best 1531 last 1531 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_2_route | 7.1 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5387/5387 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-1523688 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5416/5416 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1501341-20121 | 1501341 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1840487-11643 | 1840487 | witness | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2655346-8903 | 2655346 | gate_b.ys | 5.8 | last meaningful line 3.7 h ago (168234/168234 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-4108161-31902 | 4108161 | deck_pin | 1.7 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-4181187-26505 | 4181187 | merged_16 | 1.6 | last meaningful line -0.0 h ago (1001/1001 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | tt_setup_repair | 0.5 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-3216231 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4335/4335 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551_h-2275581 | cbx_q10 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5769/5769 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 185946 last 185946 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-glue-1608288 | glue | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 3_3_place_gp | 0.7 | overflow best 0.195 last 0.195 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7606/7606 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3454620 | sle_st_a_v1 | tt_setup_repair_grt | 0.1 | last meaningful line 0.0 h ago (783/783 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2547930 | sle_stm_v1 | postcts_gate_TT | 0.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (9076/9077 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-1783011-13404 | 1783011 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-1896183-22230 | 1896183 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t13_16 | tiles_tiles_r23_T_t13_16 | drt | 0.2 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_5 | tiles_tiles_r23_T_t20_5 | drt | 0.2 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t23_3 | tiles_tiles_r23_T_t23_3 | drt | 0.3 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_19 | tiles_tiles_r23_T_t26_19 | drt | 0.3 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_24 | tiles_tiles_r23_T_t26_24 | drt | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t6_5 | tiles_tiles_r23_T_t6_5 | drt | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_12 | tiles_tiles_r23_T_t7_12 | drt | 0.2 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_2 | tiles_tiles_r23_T_t8_2 | drt | 1.4 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (187/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | postcts_gate_TT | 4.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 73711.4 last 73711.4 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 204630 last 204630 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 8.4 | last meaningful line 2.8 h ago (1286/2309 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 120556 last 120556 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 10.6 | last meaningful line 1.5 h ago (1285/2319 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 11.1 | last meaningful line 0.3 h ago (1287/2295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 10.5 | last meaningful line 1.2 h ago (1287/2325 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_1_grt | 10.7 | repair_TNS best 10.911 last 10.911 rows 3 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_1_grt | 10.9 | last meaningful line 0.5 h ago (1280/2296 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | postcts_gate_TT | 10.6 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | hat_gate_after_FF | 9.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.1 h ago (1275/1275 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_1_grt | 9.0 | last meaningful line 0.0 h ago (3493/3514 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (1275/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 10.6 | last meaningful line 0.7 h ago (288/1296 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1387354 | ot_s81_bftile__t1 | 5_2_route | 0.6 | drt_violations best 12487 last 12487 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | tt_setup_measure_grt | 10.2 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (15218/15218 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 8.3 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-678974 | sle_su_l1 | postcts_gate_TT | 4.3 | last meaningful line 0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 5.8 | last meaningful line 0.6 h ago (264/264 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 5.8 | last meaningful line 0.2 h ago (267/267 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 5.6 | last meaningful line 0.2 h ago (322/322 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 57.1 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 5.7 | repair_TNS best 29911.9 last 29911.9 rows 77 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 1.7 | repair_TNS best 68537.4 last 68537.4 rows 25 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | so_496447_pg_26219 | so_496447_pg_26219 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | suspicious_pare | suspicious_pare | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4186051 | cbf_q00 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-4177472 | cbf_q00_s2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-4129163 | cbf_q01_s2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-4186992 | cbn_q01 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-4183640 | cbn_q11 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 19.4 | last meaningful line 5.2 h ago (1293/2320 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 97653.3 last 97653.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_1_grt | 10.1 | repair_Remaining best 131446 last 131446 rows 79 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_1_grt | 10.5 | repair_Remaining best 106062 last 106062 rows 106 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_1_grt | 10.5 | repair_Remaining best 106062 last 106062 rows 106 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | - | 22.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_1_grt | 10.4 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | pregrt_ff_hold | 8.0 | repair_TNS best 168655 last 168655 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | 5_1_grt | 11.3 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 10.5 | repair_TNS best 58744 last 58744 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 10.4 | repair_TNS best 58744 last 58744 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 11.3 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.1 h ago (1150/1150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_2_route | 10.1 | last meaningful line 0.1 h ago (1154/1154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 5_2_route | 10.5 | last meaningful line 0.2 h ago (1276/1277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_2_route | 10.4 | last meaningful line 0.1 h ago (1154/1154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_2_route | 10.4 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | hat_gate_after_TT | 10.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 10.1 | last meaningful line 2.5 h ago (318/1327 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r8c662a835-34542 | kv3_hg_v1p3__r8c662a835 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 10.9 | last meaningful line 2.8 h ago (318/1328 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | pregrt_ff_hold | 8.0 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 10.1 | repair_TNS best 6400.91 last 6400.91 rows 1290 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3245123 | ot_s81sl_leaf__t23 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3373917 | ot_s81sl_leaf__t23 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 19.2 | repair_TNS best 1.30495e+06 last 1.30495e+06 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | fundclk-kvc-kv3_hg_v1p4-4185516 | fundclk-kvc-kv3_hg_v1p4 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 181588 last 181588 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 14.8 | drt_violations best 157395 last 157395 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 219231 last 219231 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (1279/1280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 157329 last 157329 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | merged_gds_drc | 66.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 17.4 | last meaningful line 2.5 h ago (1289/2311 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 15.0 | last meaningful line 0.5 h ago (1288/2296 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 138016 last 138016 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | pregrt_ff_hold | 8.0 | repair_TNS best 36018.6 last 36018.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 10.5 | last meaningful line 0.1 h ago (1158/1158 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_1_grt | 11.1 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 14.7 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_1_grt | 11.1 | last meaningful line 0.2 h ago (1282/2292 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 5_2_route | 11.1 | last meaningful line 0.3 h ago (1288/1289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (3404/3471 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 825 last 825 rows 10 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_2_route | 11.2 | last meaningful line 0.3 h ago (273/274 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | tt_setup_repair_grt | 18.4 | repair_Violations best 58 last 58 rows 56 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | tt_setup_repair | 5.0 | repair_TNS best 4686.51 last 4686.51 rows 201 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 10.0 | last meaningful line 0.5 h ago (283/1288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair | 8.6 | repair_Violations best 443 last 466 rows 31 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_1_grt | 4.8 | repair_Remaining best 178399 last 178399 rows 18 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (2106/2123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1832678-1517 | 1832678 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1036514_ff_91965 | so_1036514_ff_91965 | signoff | 1.8 |  | NO-DATA: empty log |  |
| epyc9 | so_1036514_tt_91965 | so_1036514_tt_91965 | signoff | 1.8 |  | NO-DATA: empty log |  |
| intel1 | diecomp-ft-hd_lep0N_w-tt-67413 | diecomp-ft-hd_lep0N_w-tt | - | 4.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.7 | repair_TNS best 251721 last 251721 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 18.3 | last meaningful line 1.3 h ago (1289/2302 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 19.4 | last meaningful line 0.0 h ago (1099/1099 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 13.6 | repair_Remaining best 151775 last 151775 rows 86 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | 5_1_grt | 13.7 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 13.7 | last meaningful line 0.1 h ago (1178/1178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_1_grt | 16.6 | repair_Remaining best 31376 last 31376 rows 168 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_1_grt | 16.4 | repair_Remaining best 71376 last 71376 rows 128 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 13.7 | last meaningful line 0.8 h ago (1293/1294 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_2_route | 11.0 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 4.3 | last meaningful line 0.5 h ago (316/1320 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 19.3 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 19.4 | last meaningful line 0.3 h ago (199/199 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 16.6 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | postcts_gate_TT | 19.3 | last meaningful line 0.1 h ago (107561/107561 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | pregrt_ff_hold | 7.3 | repair_TNS best 2455.42 last 2455.42 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_2_route | 18.1 | drt_violations best 76432 last 76432 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 75.5 |  | NO-DATA: no log found |  |
| intel1 | otc-3560460-3867 | 3560460 | signoff | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | so_3855614_pg_29204 | so_3855614_pg_29204 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00__cl870de686-1875629 | cbf_q00 | selrange | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbf_q01-1335688 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5459/5459 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1596986 | cbn_q01 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551-1503948 | cbx_q10 | 3_3_place_gp | 0.2 | overflow best 0.4861 last 0.4861 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1441481 | col_h10_r0_p4__t1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 4.5 | last meaningful line 0.5 h ago (1304/1305 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 4.2 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 16.3 | drt_violations best 189376 last 189376 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (11792/11792 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.6 | last meaningful line 1.8 h ago (320/1329 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v1n-954695 | kv3_pv_v1n | 2_1_floorplan | 0.6 | last meaningful line 0.3 h ago (393/393 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (2134/2153 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1029583 | slw_fe_v1 | 3_3_place_gp | 0.5 | overflow best 0.401 last 0.401 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | tt_setup_measure | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1247911 | slw_st_a_v1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-1075816 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl92142dac-1146998 | slw_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-216681 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 4.2 | last meaningful line 2.5 h ago (70/70 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3388629 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.8 | last meaningful line 0.5 h ago (69/69 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 22.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 3.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 18.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 17.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 0.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 18.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 23.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 4.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 9.1 | repair_Violations best 8713 last 8714 rows 96 | before-window best 445968, window best 8713 | PROGRESS: repair_Violations improved 98.0 % in window |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 12.1 | drt_violations best 38770 last 38770 rows 4 | before-window best 193959, window best 38770 | PROGRESS: drt_violations improved 80.0 % in window |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 16.3 | drt_violations best 2249 last 3253 rows 22 | before-window best 2449, window best 2249 | PROGRESS: drt_violations improved 8.2 % in window |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | pregrt_ff_hold | 9.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 24.1 | drt_violations best 166 last 166 rows 23 | before-window best 4166, window best 166 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc13 | qcfix-slwfe-cts | qcfix-slwfe-cts | 4_1_cts | 4.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 10.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 10.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (11418/11418 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 18.6 | drt_violations best 4464 last 4486 rows 22 | before-window best 75553, window best 4464 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | pregrt_ff_hold | 11.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 10.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_1_grt | 10.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 17.1 | drt_violations best 2195 last 2195 rows 8 | before-window best 114299, window best 2195 | PROGRESS: drt_violations improved 98.1 % in window |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 19.4 | drt_violations best 22182 last 22182 rows 2 | before-window best 136017, window best 22182 | PROGRESS: drt_violations improved 83.7 % in window |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 18.8 | drt_violations best 13501 last 13501 rows 2 | before-window best 104795, window best 13501 | PROGRESS: drt_violations improved 87.1 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 24.3 | drt_violations best 374 last 374 rows 23 | before-window best 1038, window best 374 | PROGRESS: drt_violations improved 64.0 % in window |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 5_1_grt | 4.9 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 19.0 | drt_violations best 56 last 56 rows 26 | before-window best 3223, window best 56 | PROGRESS: drt_violations improved 98.3 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 57.2 | last meaningful line 4.4 h ago (1518/1518 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 19.3 | last meaningful line 5.3 h ago (1289/2328 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.7 | repair_Violations best 59 last 59 rows 22 | before-window best 114688, window best 59 | PROGRESS: repair_Violations improved 99.9 % in window |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 16.8 | drt_violations best 63 last 63 rows 7 | before-window best 86273, window best 63 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 19.2 | drt_violations best 165499 last 165499 rows 1 | before-window best 165499, window best 165499 | PROGRESS: drt_violations: active iteration at 118727 < best completed total 165499 (in-ite |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 16.7 | drt_violations best 11 last 11 rows 42 | before-window best 129926, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |

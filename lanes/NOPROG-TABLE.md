# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-STUCK': 1, 'GRT-LABEL': 22, 'YOUNG': 170, 'NO-DATA': 34, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 35}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 18.9 | last meaningful line 6.5 h ago (1293/2325 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 70.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 66.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 60.2 | drt_violations best 4307 last 6739 rows 23 | before-window best 4307, window best 6739 | NO-PROGRESS: drt_violations best 6739 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 60.2 | last meaningful line 31.3 h ago (288/1376 lines) | NO-PROGRESS: no new non-iteration log line for 31.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 60.2 | last meaningful line 50.2 h ago (281/1372 lines) | NO-PROGRESS: no new non-iteration log line for 50.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 60.1 | last meaningful line 49.4 h ago (282/1360 lines) | NO-PROGRESS: no new non-iteration log line for 49.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 63.2 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 63.1 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 11.5 | grt rounds 4 overflow 5:105243 -> 10:3835 -> 15:2656 -> 20:2566 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1167418 | kit | 5_1_grt | 3.2 | grt rounds 2 overflow 5:37988 -> 10:3607 | GRT-LABEL: DESIGN-FAIL: overflow 3607 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1169407 | kit | 5_1_grt | 3.2 | grt rounds 2 overflow 5:63767 -> 10:7946 | GRT-LABEL: DESIGN-FAIL: overflow 7946 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 11.9 | grt rounds 2 overflow 5:90440 -> 10:83207 | GRT-LABEL: DESIGN-FAIL: overflow 83207 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:25038 -> 10:24310 | GRT-LABEL: DESIGN-FAIL: overflow 24310 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 5_1_grt | 10.8 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 11.7 | grt rounds 2 overflow 5:72809 -> 10:42642 | GRT-LABEL: DESIGN-FAIL: overflow 42642 at round 10 > 1000 |  |
| epyc10 | physloop-cong-ff-ctrl_exact | physloop-cong-ff-ctrl_exact | 5_1_grt | 1.6 | grt rounds 2 overflow 5:22446 -> 10:7196 | GRT-LABEL: DESIGN-FAIL: overflow 7196 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 15.7 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 7.9 | grt rounds 3 overflow 5:61104 -> 10:1134 -> 15:517 | GRT-LABEL: DESIGN-FAIL: overflow 1134 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 10.1 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 12.2 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 9.9 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: overflow 50273 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-base | kvsp-capcut3-base | 5_1_grt | 1.9 | grt rounds 2 overflow 5:21616 -> 10:15738 | GRT-LABEL: DESIGN-FAIL: overflow 15738 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-nocuts | kvsp-capcut3-nocuts | 5_1_grt | 1.9 | grt rounds 2 overflow 5:16796 -> 10:10700 | GRT-LABEL: DESIGN-FAIL: overflow 10700 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-noobs | kvsp-capcut3-noobs | 5_1_grt | 1.9 | grt rounds 2 overflow 5:21248 -> 10:15509 | GRT-LABEL: DESIGN-FAIL: overflow 15509 at round 10 > 1000 |  |
| epyc9 | kvsp-capcut3-pgfin | kvsp-capcut3-pgfin | 5_1_grt | 1.9 | grt rounds 2 overflow 5:20382 -> 10:14909 | GRT-LABEL: DESIGN-FAIL: overflow 14909 at round 10 > 1000 |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 5_1_grt | 16.2 | grt rounds 4 overflow 5:111024 -> 10:2246 -> 15:1816 -> 20:1828 | GRT-LABEL: DESIGN-FAIL: overflow 2246 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 16.3 | grt rounds 2 overflow 5:60202 -> 10:37389 | GRT-LABEL: DESIGN-FAIL: overflow 37389 at round 10 > 1000 |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 15.8 | grt rounds 2 overflow 5:1477 -> 10:1419 | GRT-LABEL: DESIGN-FAIL: overflow 1419 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3000882 | cbn_q01 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 205458 last 205458 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 11.6 | last meaningful line 0.1 h ago (1285/1286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_1_grt | 11.8 | last meaningful line 0.2 h ago (2326/3482 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 15.6 | last meaningful line 0.8 h ago (1290/2302 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 8.7 | last meaningful line 0.5 h ago (1287/2303 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 14.2 | repair_Remaining best 96597 last 96597 rows 212 | YOUNG: evidence 3.1 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 14.1 | repair_TNS best 57493.4 last 57493.4 rows 6 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 13.3 | drt_violations best 168754 last 168754 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_2_route | 14.4 | drt_violations best 93437 last 93437 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_1_grt | 11.6 | last meaningful line 0.1 h ago (3612/3637 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 14.5 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 11.5 | last meaningful line 0.4 h ago (1287/1288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 311 last 311 rows 10 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 11.6 | drt_violations best 68919 last 68919 rows 3 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1136932 | kv3_pv_v2n | 4_1_cts | 3.2 | repair_Viol best 1377 last 1377 rows 222 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1162188 | kv3_pv_v2n | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 4.6 | repair_Violations best 32123 last 32123 rows 11 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 22.6 | last meaningful line 2.7 h ago (287/1319 lines) | YOUNG: evidence 3.3 h < 6 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | postcts_gate_FF | 14.4 | last meaningful line -0.0 h ago (87915/87915 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_2_route | 14.5 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-162238 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-459360-1-seed.drc | ot-rb-459360-1-seed.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_3864391_ff_70775 | so_3864391_ff_70775 | generate_abstract | 0.6 | last meaningful line 0.5 h ago (55/55 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | so_3864391_tt_70775 | so_3864391_tt_70775 | generate_abstract | 0.6 | last meaningful line 0.5 h ago (55/55 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-619776 | cbx_q10 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 38289.2 last 38289.2 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 12.5 | last meaningful line 2.7 h ago (1287/2311 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 21.2 | last meaningful line 0.5 h ago (1293/1294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 18.4 | last meaningful line 0.2 h ago (1288/1288 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 14.4 | last meaningful line 1.0 h ago (1290/2301 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 14.3 | repair_Remaining best 91085 last 91085 rows 336 | YOUNG: evidence 1.5 h < 6 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | 5_1_grt | 8.6 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 12.4 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_2_route | 10.9 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | postcts_gate_TT | 10.9 | last meaningful line 0.0 h ago (1315/1315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 12.4 | last meaningful line 0.8 h ago (312/313 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | tt_setup_repair_grt | 3.9 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_2_route | 18.4 | drt_violations best 71640 last 71640 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_2_route | 13.8 | drt_violations best 8034 last 8034 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | 5_2_route | 6.5 | drt_violations best 13107 last 13107 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_2_route | 6.6 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2655346-8903 | 2655346 | gate_b.ys | 5.3 | last meaningful line 3.3 h ago (168234/168234 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-2744551-22761 | 2744551 | gold_b.ys | 4.6 | last meaningful line 3.6 h ago (49511/49511 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-3910624-16936 | 3910624 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3948482-4189 | 3948482 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3966147-12582 | 3966147 | shorts | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3984968-15990 | 3984968 | shorts | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-4108161-31902 | 4108161 | merged_3 | 1.2 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4181187-26505 | 4181187 | macros_only_19 | 1.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-2274623 | cbf_q11 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-2277607 | cbn_q11 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbx_q10__cl89936551_h-2275581 | cbx_q10 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-glue-1608288 | glue | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-glue-988978 | glue | 3_3_place_gp | 0.5 | overflow best 0.2036 last 0.2036 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1838689 | kv3_hgi_v3 | tt_setup_repair | 0.2 | repair_Viol best 70 last 70 rows 79 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1847464 | sle_hc0 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-1228801 | sle_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7400/7400 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_c-1623927 | sle_su_c | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2277653 | slw_fe_v1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1783011-13404 | 1783011 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-1896183-22230 | 1896183 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t12_19 | tiles_tiles_r23_T_t12_19 | drt | 0.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_14 | tiles_tiles_r23_T_t1_14 | drt | 0.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t1_7 | tiles_tiles_r23_T_t1_7 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t22_3 | tiles_tiles_r23_T_t22_3 | drt | 0.5 | last meaningful line 0.0 h ago (570/570 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_2 | tiles_tiles_r23_T_t24_2 | drt | 0.0 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_2 | tiles_tiles_r23_T_t26_2 | drt | 0.5 | last meaningful line 0.0 h ago (674/674 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t7_10 | tiles_tiles_r23_T_t7_10 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_2 | tiles_tiles_r23_T_t8_2 | drt | 0.9 | last meaningful line 0.1 h ago (576/576 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | pregrt_ff_hold | 1.9 | last meaningful line 0.0 h ago (729/729 lines) | YOUNG: evidence 0.3 h < 2.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (282/1288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | pregrt_ff_hold | 2.2 | repair_TNS best 176434 last 176434 rows 100 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (1740/1747 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 73711.4 last 73711.4 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 204630 last 204630 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 120556 last 120556 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 10.1 | last meaningful line 1.0 h ago (1285/2310 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 0.1 h ago (1176/1176 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 10.0 | last meaningful line 0.7 h ago (1287/2308 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_1_grt | 10.2 | last meaningful line 0.5 h ago (1282/2302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_1_grt | 10.4 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_1_grt | 10.1 | last meaningful line 0.2 h ago (2323/3386 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (3513/3513 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_1_grt | 8.5 | last meaningful line 0.2 h ago (1282/2295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_2_route | 9.5 | last meaningful line 0.1 h ago (1150/1150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (11332/11332 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1387354 | ot_s81_bftile__t1 | postcts_gate_FF | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t1-1073394 | ot_s81_etile__t1 | 5_1_grt | 0.4 | repair_TNS best 4.155 last 4.155 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_1_grt | 9.7 | last meaningful line 0.2 h ago (2124/2156 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-678974 | sle_su_l1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (1774/1780 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 5.3 | last meaningful line 0.2 h ago (264/264 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 5.3 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 5.1 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 56.6 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-1390448 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_3_place_gp | 0.1 | overflow best 0.4495 last 0.4818 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-1390189 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 3_3_place_gp | 0.1 | overflow best 0.4922 last 0.4972 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 5.2 | repair_TNS best 35436.7 last 35436.7 rows 69 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 1.2 | repair_TNS best 76320.6 last 76320.6 rows 16 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | quirky_kowalevski | quirky_kowalevski | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_496447_pg_26219 | so_496447_pg_26219 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 18.9 | last meaningful line 4.7 h ago (1293/2319 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 97653.3 last 97653.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_1_grt | 9.6 | last meaningful line 0.5 h ago (1283/2299 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_1_grt | 10.0 | repair_Remaining best 205062 last 205062 rows 7 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | - | 21.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | pregrt_ff_hold | 10.6 | repair_TNS best 11869.3 last 11869.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_1_grt | 9.9 | last meaningful line 0.0 h ago (2503/2509 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 168655 last 168655 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 10.0 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_1_grt | 9.9 | last meaningful line 0.2 h ago (1280/2287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 10.8 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_2_route | 9.8 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | postcts_gate_FF | 9.8 | last meaningful line -0.0 h ago (5804/5804 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | postcts_gate_TT | 9.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | postcts_gate_TT | 9.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.0 h ago (1146/1146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | postcts_gate_TT | 9.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 9.6 | last meaningful line 2.0 h ago (318/1326 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 10.4 | last meaningful line 2.3 h ago (318/1327 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | pregrt_ff_hold | 7.5 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 9.6 | repair_TNS best 10564.8 last 10564.8 rows 1096 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 5_1_grt | 10.7 | repair_Remaining best 431128 last 431128 rows 22 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 18.7 | repair_TNS best 1.34442e+06 last 1.34442e+06 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | ap-render-so_1036514_ff_91965-2049400 | ap-render-so_1036514_ff_91965 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 181588 last 181588 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 7.4 | last meaningful line 0.5 h ago (1287/2295 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 14.3 | drt_violations best 157395 last 157395 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 219231 last 219231 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 7.6 | last meaningful line 0.1 h ago (1276/1276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_2_route | 13.8 | drt_violations best 4476 last 5207 rows 18 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 157329 last 157329 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | abstract_exact | 66.1 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 16.9 | last meaningful line 2.0 h ago (1289/2308 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 138016 last 138016 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 36018.6 last 36018.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_2_route | 10.0 | last meaningful line 0.0 h ago (1144/1144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 14.2 | drt_violations best 193428 last 193428 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | hat_gate_before_FF | 10.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 5_2_route | 10.6 | last meaningful line 0.3 h ago (1282/1283 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 9.5 | last meaningful line 0.3 h ago (1282/1283 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | 5_1_grt | 7.5 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 13.5 | drt_violations best 2818 last 2818 rows 4 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_2_route | 10.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | tt_setup_repair_grt | 17.9 | repair_Violations best 58 last 58 rows 56 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | tt_setup_repair | 4.5 | repair_TNS best 27184.6 last 27184.6 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (283/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair | 8.1 | repair_TNS best 2110.67 last 2110.67 rows 704 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-1938063 | kv3_pv_v6n | 4_1_cts | 4.5 | last meaningful line 0.2 h ago (8261/8261 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 5_1_grt | 4.4 | last meaningful line 0.5 h ago (1321/2019 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (275/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1832678-1517 | 1832678 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1036514_ff_91965 | so_1036514_ff_91965 | signoff | 1.3 |  | NO-DATA: empty log |  |
| epyc9 | so_1036514_tt_91965 | so_1036514_tt_91965 | signoff | 1.3 |  | NO-DATA: empty log |  |
| epyc9 | so_1501065_pg_14624 | so_1501065_pg_14624 | pg_check | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | diecomp-ft-hd_lep0N_w-tt-67413 | diecomp-ft-hd_lep0N_w-tt | - | 4.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 18.8 | last meaningful line 4.8 h ago (1289/2325 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.2 | repair_TNS best 251721 last 251721 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 17.8 | last meaningful line 0.8 h ago (1289/2297 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 18.9 | last meaningful line 0.0 h ago (2425/2432 lines) | YOUNG: evidence 3.1 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 13.1 | last meaningful line 3.0 h ago (1287/2337 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | hat_gate_before_FF | 13.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_1_grt | 16.1 | last meaningful line 0.7 h ago (1282/2299 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_1_grt | 15.9 | last meaningful line 0.7 h ago (1282/2299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 13.2 | last meaningful line 0.4 h ago (1291/1292 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | hat_gate_after_TT | 10.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (316/317 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 18.8 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 18.9 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 16.1 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | postcts_gate_TT | 18.8 | last meaningful line 0.0 h ago (1882/1882 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_2_route | 17.6 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 18.7 | drt_violations best 165499 last 165499 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 75.0 |  | NO-DATA: no log found |  |
| intel1 | otc-3017426-13742 | 3017426 | merged_2 | 0.9 | last meaningful line 0.0 h ago (677/677 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-3019589-28409 | 3019589 | merged_2 | 0.9 | last meaningful line 0.0 h ago (689/689 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | so_368391_ff_62347 | so_368391_ff_62347 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel1 | so_368391_tt_62347 | so_368391_tt_62347 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q00__cl870de686-3295676 | cbf_q00 | 3_4_place_resized | 1.3 | repair_Remaining best 182308 last 182308 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 4.0 | last meaningful line 0.2 h ago (1302/1303 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 3.7 | drt_violations best 186573 last 186573 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 15.8 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-coll_core-571002 | coll_core | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 4.1 | last meaningful line 1.3 h ago (320/1328 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v1n-954695 | kv3_pv_v1n | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_1_grt | 4.1 | repair_TNS best 41.287 last 41.287 rows 6 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1029583 | slw_fe_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-1075816 | slw_su_c | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-216681 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.7 | last meaningful line 2.0 h ago (70/70 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3388629 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 22.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 3.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 17.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 16.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | hat_gate_before_TT | 0.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 18.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 22.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 3.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 11.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 15.8 | drt_violations best 2249 last 3540 rows 21 | before-window best 2843, window best 2249 | PROGRESS: drt_violations improved 20.9 % in window |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 6.8 | last meaningful line 0.0 h ago (2776/2776 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | pregrt_ff_hold | 8.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 23.6 | drt_violations best 166 last 166 rows 23 | before-window best 5394, window best 166 | PROGRESS: drt_violations improved 96.9 % in window |  |
| epyc13 | qcfix-slwfe-cts | qcfix-slwfe-cts | 4_1_cts | 4.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 8.6 | last meaningful line 1.0 h ago (1287/1288 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_1_grt | 10.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 18.1 | drt_violations best 4498 last 4498 rows 14 | before-window best 75553, window best 4498 | PROGRESS: drt_violations improved 94.0 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 10.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 10.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 16.6 | drt_violations best 5052 last 5052 rows 4 | before-window best 114299, window best 5052 | PROGRESS: drt_violations improved 95.6 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_1_grt | 9.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | 5_1_grt | 9.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 18.9 | drt_violations best 22182 last 22182 rows 2 | before-window best 136017, window best 22182 | PROGRESS: drt_violations improved 83.7 % in window |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 18.3 | drt_violations best 104795 last 104795 rows 1 | before-window best 104795, window best 104795 | PROGRESS: drt_violations: active iteration at 21308 < best completed total 104795 (in-iter |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 18.2 | drt_violations best 4 last 4 rows 43 | before-window best 19481, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 18.1 | drt_violations best 67672 last 67672 rows 1 | before-window best 67672, window best 67672 | PROGRESS: drt_violations: active iteration at 21313 < best completed total 67672 (in-itera |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 14.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 23.8 | drt_violations best 374 last 374 rows 23 | before-window best 1038, window best 374 | PROGRESS: drt_violations improved 64.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 10.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 18.5 | drt_violations best 63 last 63 rows 23 | before-window best 4245, window best 63 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 56.7 | last meaningful line 3.9 h ago (1518/1518 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 13.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 13.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 16.3 | drt_violations best 8866 last 8866 rows 3 | before-window best 86273, window best 8866 | PROGRESS: drt_violations improved 89.7 % in window |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | tt_setup_repair | 6.8 | repair_TNS best 0 last 0 rows 270 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 16.2 | drt_violations best 11 last 11 rows 36 | before-window best 129926, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |

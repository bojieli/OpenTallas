# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-STUCK': 1, 'GRT-LABEL': 17, 'YOUNG': 180, 'NO-DATA': 36, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 18.4 | last meaningful line 6.0 h ago (1293/2324 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-NNFD-R3 decides; ne |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 69.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 66.0 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 59.7 | drt_violations best 4307 last 6739 rows 23 | before-window best 4307, window best 6739 | NO-PROGRESS: drt_violations best 6739 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 59.7 | last meaningful line 30.9 h ago (288/1375 lines) | NO-PROGRESS: no new non-iteration log line for 30.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 59.7 | last meaningful line 49.8 h ago (281/1371 lines) | NO-PROGRESS: no new non-iteration log line for 49.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 59.6 | last meaningful line 49.0 h ago (282/1360 lines) | NO-PROGRESS: no new non-iteration log line for 49.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 62.7 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 62.6 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 11.0 | grt rounds 3 overflow 5:105243 -> 10:3835 -> 15:2656 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1167418 | kit | 5_1_grt | 2.7 | grt rounds 2 overflow 5:3555 -> 10:2698 | GRT-LABEL: DESIGN-FAIL: overflow 2698 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:25038 -> 10:24310 | GRT-LABEL: DESIGN-FAIL: overflow 24310 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 11.2 | grt rounds 2 overflow 5:72809 -> 10:42642 | GRT-LABEL: DESIGN-FAIL: overflow 42642 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 22.1 | grt rounds 5 overflow 5:1780 -> 10:1531 -> 15:1250 -> 20:1250 -> 25:744 | GRT-LABEL: DESIGN-FAIL: overflow 1531 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 15.2 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 7.4 | grt rounds 3 overflow 5:61104 -> 10:1134 -> 15:517 | GRT-LABEL: DESIGN-FAIL: overflow 1134 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 9.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 21.4 | grt rounds 6 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 -> 30:992 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | kvsp-capcut3-nocuts | kvsp-capcut3-nocuts | 5_1_grt | 1.4 | grt rounds 2 overflow 5:16796 -> 10:10700 | GRT-LABEL: DESIGN-FAIL: overflow 10700 at round 10 > 1000 |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 5_1_grt | 15.7 | grt rounds 4 overflow 5:111024 -> 10:2246 -> 15:1816 -> 20:1828 | GRT-LABEL: DESIGN-FAIL: overflow 2246 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 15.8 | grt rounds 2 overflow 5:60202 -> 10:37389 | GRT-LABEL: DESIGN-FAIL: overflow 37389 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q11-3082240 | cbf_q11 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3000882 | cbn_q01 | 3_3_place_gp | 0.9 | overflow best 0.199 last 0.199 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2897239 | cbx_q10 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 205458 last 205458 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_2_route | 11.1 | last meaningful line 0.2 h ago (1280/1280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_1_grt | 11.3 | last meaningful line 0.2 h ago (1285/2294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 15.1 | last meaningful line 0.3 h ago (1290/2297 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | 5_1_grt | 8.2 | last meaningful line 0.0 h ago (1287/1289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 13.7 | last meaningful line 2.2 h ago (1287/2337 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 13.6 | repair_TNS best 61651.3 last 61651.3 rows 7 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 12.8 | drt_violations best 168754 last 168754 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_2_route | 13.9 | drt_violations best 93437 last 93437 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_1_grt | 11.1 | last meaningful line 0.2 h ago (2331/2412 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 14.0 | last meaningful line 0.2 h ago (1281/1281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (1283/1284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 13162 last 13162 rows 3 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-kit-1169407 | kit | 5_1_grt | 2.7 | last meaningful line 0.3 h ago (288/1295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 11.4 | last meaningful line 1.3 h ago (302/1312 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 11.1 | drt_violations best 68919 last 68919 rows 3 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1136932 | kv3_pv_v2n | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1162188 | kv3_pv_v2n | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | 5_1_grt | 11.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 4.1 | repair_TNS best 1.05574e+06 last 1.05574e+06 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | postcts_gate_FF | 13.9 | last meaningful line 0.1 h ago (870/870 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | postcts_gate_FF | 14.0 | last meaningful line 0.1 h ago (126807/126807 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | physloop-cong-ff-ctrl_exact | physloop-cong-ff-ctrl_exact | 5_1_grt | 1.1 | last meaningful line 0.7 h ago (274/1282 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_3135677_ff_61711 | so_3135677_ff_61711 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | so_3135677_tt_61711 | so_3135677_tt_61711 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | so_3864391_ff_70775 | so_3864391_ff_70775 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_3864391_tt_70775 | so_3864391_tt_70775 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-619776 | cbx_q10 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 38289.2 last 38289.2 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 12.0 | last meaningful line 2.2 h ago (1287/2308 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_2_route | 20.7 | last meaningful line 0.2 h ago (1292/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_2_route | 17.9 | last meaningful line 0.1 h ago (1159/1159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 13.9 | last meaningful line 0.5 h ago (1290/2297 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 13.8 | last meaningful line 0.5 h ago (1293/2306 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 62865.2 last 62865.2 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc13 | dpkit-hd_tile-608212 | hd_tile | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_2_route | 10.4 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | hat_gate_after_TT | 10.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_2_route | 11.9 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (2067/2085 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | 5_2_route | 17.9 | last meaningful line 0.5 h ago (305/306 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_2_route | 13.3 | drt_violations best 78912 last 78912 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | 5_2_route | 6.0 | drt_violations best 13107 last 13107 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | postcts_gate_FF | 5.4 | last meaningful line 0.1 h ago (542/542 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2655346-8903 | 2655346 | gate_b.ys | 4.8 | last meaningful line 2.7 h ago (168234/168234 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-2744551-22761 | 2744551 | gold_b.ys | 4.1 | last meaningful line 3.1 h ago (49511/49511 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-3260518-9397 | 3260518 | deck_pin | 1.6 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3910624-16936 | 3910624 | merged_3 | 0.9 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3948482-4189 | 3948482 | merged_0 | 0.9 | last meaningful line 0.0 h ago (1319/1319 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3966147-12582 | 3966147 | parent_only_1 | 0.9 | last meaningful line -0.0 h ago (1310/1310 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3984968-15990 | 3984968 | deck_pin | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-4108161-31902 | 4108161 | deck_pin | 0.7 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-4127700-26764 | 4127700 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-4181187-26505 | 4181187 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 9.8 | repair_TNS best 51781.6 last 51781.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 9.8 | repair_TNS best 51781.6 last 51781.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | so_4014661_pg_95986 | so_4014661_pg_95986 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | so_4014960_pg_65191 | so_4014960_pg_65191 | pg_check | 0.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t0_5 | tiles_tiles_r23_T_t0_5 | drt | 0.1 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t12_5 | tiles_tiles_r23_T_t12_5 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t13_19 | tiles_tiles_r23_T_t13_19 | drt | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_27 | tiles_tiles_r23_T_t21_27 | drt | 0.3 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_2 | tiles_tiles_r23_T_t26_2 | drt | 0.0 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_27 | tiles_tiles_r23_T_t27_27 | drt | 0.0 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_3 | tiles_tiles_r23_T_t5_3 | drt | 0.6 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t8_2 | tiles_tiles_r23_T_t8_2 | drt | 0.4 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | clever_johnson | clever_johnson | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q01-2702418 | cbf_q01 | tt_setup_repair | 1.4 | repair_TNS best 96.284 last 96.284 rows 191 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-2237969 | cbn_q00 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-2443727 | cbn_q01 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8244/8244 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 73711.4 last 73711.4 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | tt_setup_measure | 6.4 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 120556 last 120556 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_1_grt | 9.6 | last meaningful line 0.5 h ago (1285/2298 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_1_grt | 10.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | 5_1_grt | 9.5 | last meaningful line 0.2 h ago (1287/2292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | 5_1_grt | 9.7 | last meaningful line 0.0 h ago (1282/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_1_grt | 9.6 | last meaningful line 0.1 h ago (1173/1173 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (3422/3490 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (3435/3467 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.1 h ago (1170/1170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | postcts_gate_TT | 9.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | tt_setup_repair_grt | 8.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (3479/3494 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 5.5 | last meaningful line 0.5 h ago (11312/11312 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 8.1 | last meaningful line 0.5 h ago (1287/1288 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_1_grt | 9.2 | last meaningful line 1.1 h ago (1319/2044 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 7.3 | last meaningful line 0.5 h ago (281/282 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-678974 | sle_su_l1 | 5_1_grt | 3.3 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 4.8 | last meaningful line 0.4 h ago (262/262 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 4.8 | last meaningful line 0.4 h ago (263/263 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 4.6 | last meaningful line 0.3 h ago (316/316 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 56.1 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-807293 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_3_place_gp | 0.1 | overflow best 0.3432 last 0.3639 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-807387 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 3_3_place_gp | 0.1 | overflow best 0.4922 last 0.4923 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 4.7 | repair_TNS best 41105.2 last 41105.2 rows 61 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 0.7 | repair_TNS best 85484.8 last 85484.8 rows 6 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | otc-803123-5745 | 803123 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_496447_pg_26219 | so_496447_pg_26219 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 18.4 | last meaningful line 4.2 h ago (1293/2317 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (1287/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 97653.3 last 97653.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | 5_1_grt | 9.1 | last meaningful line 0.0 h ago (1283/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | 5_1_grt | 9.5 | last meaningful line 0.2 h ago (1283/2289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.3 | repair_TNS best 16614.1 last 16614.1 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 121200 last 121200 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_1_grt | 9.4 | last meaningful line 0.5 h ago (1284/2293 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 168655 last 168655 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 35430 last 35430 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 9.4 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | postcts_gate_FF | 9.3 | last meaningful line 0.0 h ago (30823/30823 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_1_grt | 9.3 | last meaningful line 0.1 h ago (3495/3521 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (2319/2430 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_1_grt | 9.1 | last meaningful line 0.2 h ago (2318/3370 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | hat_gate_after_FF | 9.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_1_grt | 9.4 | last meaningful line 0.2 h ago (2318/3354 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | hat_gate_before_FF | 9.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 9.1 | last meaningful line 1.5 h ago (318/1325 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 10.2 | last meaningful line 2.3 h ago (320/1329 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 9.9 | last meaningful line 1.8 h ago (318/1326 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | pregrt_ff_hold | 7.0 | repair_TNS best 52237.5 last 52237.5 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 9.1 | repair_TNS best 44156.4 last 44156.4 rows 897 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 18.4 | drt_violations best 136017 last 136017 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3345424 | ot_s81sl_leaf__t23 | 3_3_place_gp | 3.1 | overflow best 0.3017 last 0.3106 rows 479 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 17.8 | drt_violations best 104795 last 104795 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_2_route | 17.5 | last meaningful line 0.5 h ago (301/302 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_2_route | 10.2 | drt_violations best 7960 last 7960 rows 2 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 5_1_grt | 10.2 | last meaningful line 0.3 h ago (156/156 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 18.2 | grt_hold_TNS best 1.36934e+06 last 1.36934e+06 rows 5 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 181588 last 181588 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (1287/1289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 13.8 | last meaningful line 0.5 h ago (1296/1297 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 219231 last 219231 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_2_route | 7.1 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_2_route | 13.3 | drt_violations best 4999 last 4999 rows 5 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 157329 last 157329 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | abstract_exact | 65.6 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 16.4 | last meaningful line 1.5 h ago (1289/2304 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 14.0 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 138016 last 138016 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 176448 last 176448 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | hat_gate_after_FF | 9.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 13.7 | last meaningful line 0.2 h ago (1299/1300 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_1_grt | 10.1 | last meaningful line 0.2 h ago (3447/3506 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 95106 last 95106 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 5_2_route | 10.1 | last meaningful line 0.2 h ago (1276/1277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.2 h ago (1278/1279 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 13.0 | drt_violations best 14414 last 14414 rows 3 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 9.1 | last meaningful line 3.0 h ago (318/1328 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | postcts_gate_TT | 10.2 | last meaningful line 0.0 h ago (1116/1116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | tt_setup_repair_grt | 17.4 | repair_Violations best 261 last 340 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (11193/11193 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 5_1_grt | 9.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair | 7.6 | repair_TNS best 2110.67 last 2110.67 rows 574 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-1938063 | kv3_pv_v6n | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (8123/8123 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (284/1294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (2110/2156 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | tt_setup_measure_grt | 3.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | kvsp-capcut3-base | kvsp-capcut3-base | 5_1_grt | 1.4 | last meaningful line 1.0 h ago (299/1309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kvsp-capcut3-noobs | kvsp-capcut3-noobs | 5_1_grt | 1.4 | last meaningful line 1.0 h ago (299/1309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kvsp-capcut3-pgfin | kvsp-capcut3-pgfin | 5_1_grt | 1.4 | last meaningful line 1.0 h ago (299/1309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-1591558-2770 | 1591558 | session | 0.2 | last meaningful line 0.2 h ago (1551/1551 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1036514_ff_91965 | so_1036514_ff_91965 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc9 | so_1036514_tt_91965 | so_1036514_tt_91965 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc9 | so_1501065_ff_14624 | so_1501065_ff_14624 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_1501065_tt_14624 | so_1501065_tt_14624 | - | 0.3 |  | NO-DATA: no log found |  |
| intel1 | diecomp-ft-hd_lep0N_w-tt-67413 | diecomp-ft-hd_lep0N_w-tt | - | 3.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 18.3 | last meaningful line 4.3 h ago (1289/2322 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 12.6 | repair_TNS best 79464 last 79464 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 12.7 | repair_TNS best 251721 last 251721 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 17.3 | last meaningful line 0.3 h ago (1289/2294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 18.4 | last meaningful line 1.8 h ago (1289/2310 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 12.6 | last meaningful line 2.5 h ago (1287/2332 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 12.7 | last meaningful line 0.1 h ago (3561/3592 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | 5_1_grt | 15.6 | last meaningful line 0.2 h ago (1282/2288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | 5_1_grt | 15.4 | last meaningful line 0.2 h ago (1282/2287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 12.7 | last meaningful line 0.5 h ago (1287/1288 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_1_grt | 10.0 | last meaningful line 0.2 h ago (1282/2294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 18.3 | last meaningful line 0.5 h ago (276/277 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 18.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | tt_setup_repair_grt | 15.6 | repair_Violations best 46 last 60 rows 91 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | postcts_gate_TT | 18.3 | last meaningful line 0.1 h ago (875/875 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (7624/7624 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | 5_2_route | 17.1 | last meaningful line 0.1 h ago (299/300 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 18.2 | drt_violations best 165499 last 165499 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | abstract_exact | 17.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 74.5 |  | NO-DATA: no log found |  |
| intel1 | otc-3017426-13742 | 3017426 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | otc-3019589-28409 | 3019589 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbf_q00__cl870de686-3295676 | cbf_q00 | 3_3_place_gp | 0.8 | overflow best 0.3876 last 0.3876 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-cbf_q01-3411600 | cbf_q01 | 3_3_place_gp | 0.8 | overflow best 0.1937 last 0.1937 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3294684 | cbn_q11 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 3.5 | last meaningful line 0.2 h ago (1298/1299 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 15.3 | last meaningful line 0.2 h ago (1178/1178 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (1295/1296 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 15.3 | last meaningful line 0.2 h ago (1294/1295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 3.6 | last meaningful line 0.8 h ago (320/1326 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_1_grt | 3.6 | repair_Remaining best 256376 last 256376 rows 157 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-216681 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 3.2 | last meaningful line 1.5 h ago (70/70 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-3388629 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 0.8 | overflow best 0.6409 last 0.6409 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 21.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | 5_2_route | 2.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 17.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 16.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 17.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 23.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 22.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 3.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 15.3 | drt_violations best 2249 last 4000 rows 20 | before-window best 4155, window best 2249 | PROGRESS: drt_violations improved 45.9 % in window |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 6.3 | last meaningful line 0.0 h ago (2436/2436 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 23.1 | drt_violations best 166 last 166 rows 23 | before-window best 32782, window best 166 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc13 | qcfix-slwfe-cts | qcfix-slwfe-cts | 4_1_cts | 3.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 9.9 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | 5_1_grt | 9.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 17.6 | drt_violations best 5821 last 5821 rows 4 | before-window best 75553, window best 5821 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 10.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 16.1 | drt_violations best 18029 last 18029 rows 3 | before-window best 114299, window best 18029 | PROGRESS: drt_violations improved 84.2 % in window |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 17.7 | drt_violations best 4 last 4 rows 43 | before-window best 89605, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 17.6 | drt_violations best 67672 last 67672 rows 1 | before-window best 67672, window best 67672 | PROGRESS: drt_violations: active iteration at 33419 < best completed total 67672 (in-itera |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 23.3 | drt_violations best 474 last 474 rows 22 | before-window best 1038, window best 474 | PROGRESS: drt_violations improved 54.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 10.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | tt_setup_repair_grt | 7.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 18.0 | drt_violations best 63 last 63 rows 23 | before-window best 8025, window best 63 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 56.2 | last meaningful line 3.4 h ago (1518/1518 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 12.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 12.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 15.8 | drt_violations best 14132 last 14132 rows 2 | before-window best 86273, window best 14132 | PROGRESS: drt_violations improved 83.6 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 15.7 | drt_violations best 13 last 13 rows 30 | before-window best 129926, window best 13 | PROGRESS: drt_violations improved 100.0 % in window |  |

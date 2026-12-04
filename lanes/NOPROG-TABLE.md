# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 17, 'YOUNG': 190, 'NO-DATA': 43, 'KEEP': 8, 'EXCLUDED': 2, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 12.2 | last meaningful line 6.5 h ago (1287/2330 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.4 | overflow best 0.2983 last 0.4768 rows 1255 | before-window best 0.2983, window best 0.4373 | NO-PROGRESS: overflow best 0.4373 vs 0.2983 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 66.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 63.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 62.6 | drt_violations best 4 last 4 rows 57 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | hat_gate_before_FF | 14.3 | last meaningful line 0.0 h ago (63/63 lines) | UNSIGNABLE: tt_setup_keep.log latest setup WNS -359.19 ps (< -300, gate TT >= -42); job age  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 56.7 | drt_violations best 4307 last 6818 rows 22 | before-window best 4307, window best 6818 | NO-PROGRESS: drt_violations best 6818 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 56.7 | last meaningful line 28.6 h ago (288/1373 lines) | NO-PROGRESS: no new non-iteration log line for 28.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 56.7 | last meaningful line 47.4 h ago (281/1370 lines) | NO-PROGRESS: no new non-iteration log line for 47.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 56.6 | last meaningful line 46.6 h ago (282/1359 lines) | NO-PROGRESS: no new non-iteration log line for 46.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 59.7 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 59.6 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 8.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 8.2 | grt rounds 2 overflow 5:72809 -> 10:42642 | GRT-LABEL: DESIGN-FAIL: overflow 42642 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 7.4 | grt rounds 2 overflow 5:16725 -> 10:12975 | GRT-LABEL: DESIGN-FAIL: overflow 12975 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 12.2 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: overflow 106523 at round 10 > 1000 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:2661 -> 10:1046 | GRT-LABEL: DESIGN-FAIL: overflow 1046 at round 10 > 1000 |  |
| epyc13 | physloop-cong-ctrl_screen | physloop-cong-ctrl_screen | 5_1_grt | 0.9 | grt rounds 2 overflow 5:18093 -> 10:2390 | GRT-LABEL: DESIGN-FAIL: overflow 2390 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 6.6 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 18.4 | grt rounds 6 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 -> 30:992 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 6.4 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: overflow 65462 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 13.3 | grt rounds 2 overflow 5:58162 -> 10:42367 | GRT-LABEL: DESIGN-FAIL: overflow 42367 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 15.3 | grt rounds 2 overflow 5:33183 -> 10:31511 | GRT-LABEL: DESIGN-FAIL: overflow 31511 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 12.6 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-3562909 | col_h9_r0_p3__t1 | 5_1_grt | 0.3 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | tt_setup_repair | 5.1 | repair_TNS best 10381.7 last 10381.7 rows 295 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_1_grt | 8.1 | last meaningful line 0.1 h ago (3608/3634 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (1287/2297 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 12.1 | last meaningful line 0.5 h ago (1291/2300 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 123184 last 123184 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | tt_setup_repair_grt | 10.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 10.6 | last meaningful line 0.2 h ago (1288/2295 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 9.8 | last meaningful line 0.0 h ago (1272/1272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_2_route | 10.9 | last meaningful line 0.0 h ago (1283/1284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 58744 last 58744 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_1_grt | 8.0 | last meaningful line 0.2 h ago (2333/3368 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 8.0 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | tt_setup_repair | 8.0 | repair_Violations best 351 last 571 rows 39 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9996/9996 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | hat_gate_before_TT | 19.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | abstract_exact | 19.0 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | 5_1_grt | 10.9 | repair_Remaining best 305891 last 305891 rows 203 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 11.0 | last meaningful line 0.1 h ago (2052/2058 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 16.2 | drt_violations best 6148 last 6148 rows 3 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 3.3 | last meaningful line 0.1 h ago (1321/1321 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | eco2-base-1344787 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 17.7 | last meaningful line 0.7 h ago (2348/3562 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 14.9 | last meaningful line 0.2 h ago (1288/2293 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 10.9 | last meaningful line 0.2 h ago (1290/2295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 10.8 | repair_Remaining best 123294 last 123294 rows 222 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | hat_gate_before_FF | 8.9 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-coll_core-301296 | coll_core | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | tt_setup_repair_grt | 7.4 | repair_Viol best 49 last 49 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | postcts_gate_FF | 14.9 | last meaningful line 0.2 h ago (111417/111417 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | postcts_gate_FF | 10.3 | last meaningful line -0.0 h ago (7803/7803 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | tt_setup_repair_grt | 3.0 | last meaningful line 0.2 h ago (238/238 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (2085/2100 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1528093 | slw_su_l1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-fin-1380551 | eco2-fin | 5_3_fillcell | 0.2 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1070589-9937 | 1070589 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1110254-24692 | 1110254 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1406434-26847 | 1406434 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-242796-32280 | 242796 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2655346-8903 | 2655346 | gate_b.ys | 1.8 | last meaningful line -0.0 h ago (7313/7313 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2744551-22761 | 2744551 | gold_b.ys | 1.1 | last meaningful line 0.2 h ago (49511/49511 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3978724-17811 | 3978724 | extract | 4.2 | last meaningful line 4.2 h ago (1/1 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-475094-28930 | 475094 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-475261-29510 | 475261 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-666043-23482 | 666043 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | physloop-cong-dens | physloop-cong-dens | 3_3_place_gp | 0.9 | overflow best 0.0995 last 0.0995 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | physloop-cong-halo | physloop-cong-halo | 3_3_place_gp | 0.9 | overflow best 0.0994 last 0.0994 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | physloop-cong-widen_arm-3614597 | physloop-cong-widen_arm | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | qcfix-slwfe-cts | qcfix-slwfe-cts | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | qcfix-slwfe-grt-new | qcfix-slwfe-grt-new | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | diecomp-ft-hd_host_e-tt-3064548 | diecomp-ft-hd_host_e-tt | - | 0.5 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | tt_setup_repair | 0.1 | repair_TNS best 148302 last 148302 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 3.7 | last meaningful line 0.2 h ago (593/593 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | otc-1597508-13161 | 1597508 | e515fc1db39b | 1.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-1609251-29674 | 1609251 | e515fc1db39b | 1.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-166802-31369 | 166802 | e515fc1db39b | 1.5 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-2126692-26940 | 2126692 | e515fc1db39b | 0.8 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-2257930-25916 | 2257930 | e515fc1db39b | 0.8 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-2309304-9625 | 2309304 | e515fc1db39b | 0.8 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | otc-2566367-16013 | 2566367 | e515fc1db39b | 0.7 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | otc-3220614-27916 | 3220614 | e515fc1db39b | 1.9 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-3261157-4326 | 3261157 | e515fc1db39b | 0.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-348712-4494 | 348712 | e515fc1db39b | 1.5 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-361248-15646 | 361248 | e515fc1db39b | 1.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-377251-2674 | 377251 | e515fc1db39b | 1.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-3863871-29510 | 3863871 | e515fc1db39b | 1.7 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-3997602-485 | 3997602 | parent | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-4064247-14285 | 4064247 | e515fc1db39b | 0.0 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-4183132-6751 | 4183132 | e515fc1db39b | 1.6 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-424445-22606 | 424445 | e515fc1db39b | 1.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-481209-3533 | 481209 | e515fc1db39b | 1.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | otc-536694-20252 | 536694 | e515fc1db39b | 1.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | pgchk_3c080a48_1653548 | pgchk_3c080a48_1653548 | run | 1.0 | last meaningful line 0.5 h ago (2013/2013 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | pgchk_a4base_1653409 | pgchk_a4base_1653409 | run | 1.0 | last meaningful line 0.4 h ago (2013/2013 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | so_1737769_pg_8540 | so_1737769_pg_8540 | pg_check | 0.6 | last meaningful line 0.1 h ago (2013/2013 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | so_2610932_pg_46009 | so_2610932_pg_46009 | pg_check | 0.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | so_2610994_pg_11409 | so_2610994_pg_11409 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t14_11 | tiles_tiles_r23_T_t14_11 | drt | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t14_8 | tiles_tiles_r23_T_t14_8 | drt | 0.1 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_4 | tiles_tiles_r23_T_t15_4 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_2 | tiles_tiles_r23_T_t16_2 | drt | 0.9 | last meaningful line 0.1 h ago (527/527 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t25_3 | tiles_tiles_r23_T_t25_3 | drt | 1.4 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_3 | tiles_tiles_r23_T_t3_3 | drt | 1.2 | last meaningful line 0.0 h ago (697/697 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_2 | tiles_tiles_r23_T_t4_2 | drt | 0.8 | last meaningful line 0.0 h ago (691/691 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_3 | tiles_tiles_r23_T_t4_3 | drt | 1.9 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-768255 | cbf_q01 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9986 last 0.9986 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-796047 | cbn_q00 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-774849 | cbn_q01 | 3_2_place_iop | 0.2 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4734/4734 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 0.8 h ago (73/82 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 0.5 h ago (72/78 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 4.4 | last meaningful line -0.0 h ago (453/453 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 171204 last 171204 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 181195 last 181195 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 172405 last 172405 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 55288.6 last 55288.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | pregrt_ff_hold | 6.7 | repair_TNS best 168182 last 168182 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 43223.4 last 43223.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 53969.6 last 53969.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 53969.6 last 53969.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 230321 last 230321 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-hd_host_w-4026470 | hd_host_w | 5_2_route | 3.7 | drt_violations best 24581 last 24581 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-hd_spn-4182931 | hd_spn | 5_2_route | 3.6 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kit_spare-3575428 | kit_spare | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (10116/10116 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 6.6 | last meaningful line 2.8 h ago (311/1321 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 2.5 | last meaningful line 0.3 h ago (11087/11087 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 5.1 | last meaningful line 1.0 h ago (1277/1278 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2482535 | sle_ctl | 3_3_place_gp | 1.9 | overflow best 0.2286 last 0.6251 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | postcts_gate_TT | 4.3 | last meaningful line 0.1 h ago (972/972 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-2590597 | sle_su_c | 3_3_place_gp | 1.9 | overflow best 0.2523 last 0.2523 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-678974 | sle_su_l1 | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (3705/3705 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 1.8 | last meaningful line 0.4 h ago (250/250 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 1.8 | last meaningful line 0.6 h ago (251/251 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 1.6 | last meaningful line 0.4 h ago (253/253 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 53.1 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-4025196 | eco2-base | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 1.7 | repair_TNS best 78134.4 last 78134.4 rows 14 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | diecomp-ft-hd_host_w-tt-2552455 | diecomp-ft-hd_host_w-tt | sta | 0.4 | last meaningful line 0.0 h ago (7314/7316 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | diecomp-ft-hd_lep0N-tt-2552387 | diecomp-ft-hd_lep0N-tt | sta | 0.4 | last meaningful line 0.0 h ago (6000/6002 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | diecomp-ft-hd_spn-tt-2552302 | diecomp-ft-hd_spn-tt | sta | 0.4 | last meaningful line -0.0 h ago (9076/9078 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 15.4 | last meaningful line 3.0 h ago (1293/2313 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 15.4 | last meaningful line 1.3 h ago (1293/2303 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 107376 last 107376 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | tt_setup_repair | 6.4 | repair_TNS best 25633 last 25633 rows 137 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 109713 last 109713 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 101651 last 101651 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 101651 last 101651 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 14.6 | drt_violations best 75553 last 75553 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 121200 last 121200 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 36639.7 last 36639.7 rows 32 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 22652.7 last 22652.7 rows 76 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 185946 last 185946 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 185946 last 185946 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 148075 last 148075 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.1 h ago (1169/1169 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_1_grt | 6.3 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 13.1 | drt_violations best 114299 last 114299 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 53969.6 last 53969.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 53969.6 last 53969.6 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | pregrt_ff_hold | 6.1 | repair_Violations best 4955 last 5058 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 7.2 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | pregrt_ff_hold | 6.9 | repair_Violations best 2568 last 2576 rows 112 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 5_1_grt | 6.1 | last meaningful line 1.8 h ago (304/1313 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 6.1 | repair_TNS best 374207 last 374207 rows 212 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 15.4 | last meaningful line 0.5 h ago (279/280 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3345424 | ot_s81sl_leaf__t23 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 14.8 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_2_route | 14.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_2_route | 7.2 | last meaningful line 0.3 h ago (285/286 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 14.6 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 15.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | tt_setup_repair | 0.8 | repair_TNS best 1755.51 last 1755.51 rows 283 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 106133 last 106133 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 10.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 219231 last 219231 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_2_route | 10.3 | last meaningful line 0.5 h ago (1289/1290 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | tt_setup_repair | 3.9 | repair_TNS best 910.262 last 910.262 rows 249 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 11.0 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6124/6124 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1201/1201 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 10.7 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 5_2_route | 7.1 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (1279/2290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.5 h ago (1289/1290 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 6.1 | last meaningful line 0.1 h ago (318/319 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | generate_abstract | 26.4 | last meaningful line -0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 4_1_cts | 1.0 | last meaningful line 0.2 h ago (10042/10042 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | tt_setup_repair | 6.0 | repair_TNS best 358.039 last 358.039 rows 317 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (9801/9801 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-1938063 | kv3_pv_v6n | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl67389ecd-3134274 | sle_st_a_v1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6388/6388 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 4_1_cts | 0.8 | last meaningful line -0.0 h ago (5117/5117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3135337 | slw_su_c | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1902995-2237 | 1902995 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_4046133_pg_95234b7118 | so_4046133_pg_95234b7118 | - | 2.7 |  | NO-DATA: no log found |  |
| intel1 | diecomp-ft-hd_lep0N_w-tt-67413 | diecomp-ft-hd_lep0N_w-tt | - | 0.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 15.3 | last meaningful line 1.3 h ago (1289/2301 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.6 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.7 | repair_TNS best 251721 last 251721 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.7 | repair_TNS best 122633 last 122633 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 14.3 | last meaningful line 1.0 h ago (1288/2297 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 15.4 | repair_Remaining best 202303 last 202303 rows 75 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 5_1_grt | 12.7 | last meaningful line 0.2 h ago (1176/1176 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 9.6 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.7 | repair_TNS best 66945.3 last 66945.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 9.7 | last meaningful line 0.3 h ago (1285/2291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 12.6 | repair_TNS best 30810.9 last 30810.9 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 12.4 | repair_TNS best 30810.9 last 30810.9 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | hat_gate_after_TT | 9.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (2314/3346 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 12.8 | drt_violations best 86273 last 86273 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5964/5964 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 12.8 | last meaningful line 1.8 h ago (280/1288 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | pregrt_ff_hold | 15.4 | repair_TNS best 128253 last 128253 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 15.3 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 3.3 | last meaningful line 0.2 h ago (7239/7239 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | postcts_gate_FF | 14.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 15.2 | last meaningful line 0.5 h ago (278/279 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_2_route | 14.0 | drt_violations best 57876 last 57876 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 71.5 |  | NO-DATA: no log found |  |
| intel1 | so_4148748_ff_74664 | so_4148748_ff_74664 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| intel1 | so_4148748_tt_74664 | so_4148748_tt_74664 | merged_gds_drc | 0.6 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-1876519 | cbx_q10 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-1879558 | cbx_q10 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | postcts_gate_TT | 0.5 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 12.3 | last meaningful line 2.7 h ago (1287/2328 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | hat_gate_before_TT | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_1_grt | 12.3 | last meaningful line 0.2 h ago (2320/3419 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_LP__t2-1883216 | dsdv_slice_lepw_mu_LP__t2 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_LP__t2-1887588 | dsdv_slice_lepw_mu_LP__t2 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 0.6 | repair_Violations best 9980 last 9980 rows 60 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3808876 | slw_fe_v1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-216681 | svc_hi_dsdv_svc_rs__t4 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2391669-32071 | 2391669 | drt | 0.5 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 18.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_2_route | 12.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_2_route | 12.3 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 14.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 13.2 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | 5_2_route | 4.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_1_grt | 14.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 20.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 19.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_1_grt | 0.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_1_grt | 11.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | pregrt_ff_hold | 7.3 | last meaningful line 0.1 h ago (72/72 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 12.3 | drt_violations best 2249 last 13050 rows 18 | before-window best 98913, window best 2249 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | pregrt_ff_hold | 9.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2808094 | col_h9_r0_p5__t1 | 5_1_grt | 10.9 | grt_overflow best 0 last 44 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 20.1 | drt_violations best 878 last 878 rows 14 | before-window best 221526, window best 878 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | tt_setup_repair_grt | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 18.5 | drt_violations best 224 last 236 rows 43 | before-window best 15434, window best 224 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | pregrt_ff_hold | 6.3 | repair_Violations best 1362 last 1364 rows 113 | before-window best 341976, window best 1362 | PROGRESS: repair_Violations improved 99.6 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 14.8 | drt_violations best 167 last 167 rows 15 | before-window best 105920, window best 167 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | tt_setup_repair | 4.0 | repair_TNS best 0 last 0 rows 472 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 14.7 | drt_violations best 5 last 5 rows 25 | before-window best 89605, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 7.2 | last meaningful line 0.3 h ago (6335/6335 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | pregrt_ff_hold | 4.1 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 13.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 837 last 837 rows 20 | before-window best 1146, window best 837 | PROGRESS: drt_violations improved 27.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | 5_1_grt | 7.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-serdes__t14-2116633 | serdes__t14 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 15.0 | drt_violations best 420 last 420 rows 16 | before-window best 38145, window best 420 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 53.2 | last meaningful line 0.4 h ago (1518/1518 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 12.7 | drt_violations best 24601 last 24601 rows 3 | before-window best 129926, window best 24601 | PROGRESS: drt_violations improved 81.1 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |

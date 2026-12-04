# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-STUCK': 1, 'NO-PROGRESS': 7, 'GRT-LABEL': 14, 'YOUNG': 186, 'NO-DATA': 42, 'KEEP': 7, 'EXCLUDED': 2, 'PROGRESS': 37}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | tt_setup_repair_grt | 9.4 | repair_Violations best 0 last 0 rows 34 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -347.96 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 67.7 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 64.0 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 57.7 | drt_violations best 4307 last 6739 rows 23 | before-window best 4307, window best 6739 | NO-PROGRESS: drt_violations best 6739 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 57.7 | last meaningful line 29.3 h ago (288/1374 lines) | NO-PROGRESS: no new non-iteration log line for 29.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 57.7 | last meaningful line 48.2 h ago (281/1371 lines) | NO-PROGRESS: no new non-iteration log line for 48.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 57.6 | last meaningful line 47.4 h ago (282/1359 lines) | NO-PROGRESS: no new non-iteration log line for 47.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 60.7 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 60.6 | last meaningful line 20.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:105243 -> 10:3835 | GRT-LABEL: DESIGN-FAIL: overflow 3835 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 9.2 | grt rounds 2 overflow 5:72809 -> 10:42642 | GRT-LABEL: DESIGN-FAIL: overflow 42642 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi-3984613 | kv3_hgi | 5_1_grt | 8.2 | grt rounds 2 overflow 5:16725 -> 10:12975 | GRT-LABEL: DESIGN-FAIL: overflow 12975 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-239739 | kv3_pv_v5e | 5_1_grt | 12.9 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: overflow 106523 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 7.6 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 7.6 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 19.4 | grt rounds 6 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 -> 30:992 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:58714 -> 10:42356 | GRT-LABEL: DESIGN-FAIL: overflow 42356 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 13.6 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 205458 last 205458 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_1_grt | 9.1 | last meaningful line 0.2 h ago (1283/2294 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | 5_1_grt | 9.3 | last meaningful line 0.2 h ago (2322/2416 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 13.1 | last meaningful line 1.5 h ago (1291/2312 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 5172.95 last 5172.95 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 11.7 | last meaningful line 0.2 h ago (1287/2292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | 5_1_grt | 11.6 | repair_TNS best 79907.7 last 79907.7 rows 4 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 172512 last 172512 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_2_route | 10.8 | last meaningful line 0.3 h ago (1286/1287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (1293/1294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_1_grt | 12.0 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | 5_1_grt | 9.0 | last meaningful line 0.1 h ago (1175/1175 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 103308 last 103308 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kit-1167418 | kit | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7291/7291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kit-1169407 | kit | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7141/7141 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 9.1 | drt_violations best 193959 last 193959 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | pregrt_ff_hold | 8.3 | repair_TNS best 53868.5 last 53868.5 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-kv3_pv_v2n-1136932 | kv3_pv_v2n | 3_3_place_gp | 0.7 | overflow best 0.5986 last 0.5986 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-1162188 | kv3_pv_v2n | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | pregrt_ff_hold | 9.0 | repair_TNS best 61685.6 last 61685.6 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3598442 | ot_s81sl_leaf__t12 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (10214/10214 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 20.1 | last meaningful line 0.3 h ago (287/1296 lines) | YOUNG: evidence 0.8 h < 6 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | hat_gate_after_TT | 11.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | postcts_gate_TT | 12.0 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | generate_abstract | 17.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 4.3 | last meaningful line 0.0 h ago (1492/1492 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | eco2-base-1344787 | eco2-base | - | 3.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_1_grt | 9.7 | last meaningful line 0.0 h ago (1176/1176 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1629728 | col_h9_r0_p2__t1 | 5_1_grt | 18.5 | last meaningful line 0.3 h ago (3664/3690 lines) | YOUNG: evidence 3.9 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2868299 | col_h9_r0_p3__t1 | 5_1_grt | 11.6 | last meaningful line 1.0 h ago (1290/2309 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_1_grt | 11.6 | last meaningful line 0.0 h ago (3739/3743 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3037837 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2187411 | col_h9_r1__t1 | 5_1_grt | 9.7 | last meaningful line 0.2 h ago (2318/3410 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3013251 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-kv3_hgi_v4-4019084 | kv3_hgi_v4 | hat_gate_before_FF | 8.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-2204033 | serdes__t1 | postcts_gate_TT | 9.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1848220 | sle_ctl | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1432/1432 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3506299 | sle_fw_v1 | postcts_gate_FF | 15.6 | last meaningful line 1.0 h ago (111417/111417 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3905999 | sle_hc0 | 5_2_route | 11.1 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1657821 | sle_st_a_v1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | hat_gate_before_TT | 3.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-fin-1380551 | eco2-fin | 6_report | 0.9 | last meaningful line 0.2 h ago (38/38 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1070589-9937 | 1070589 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1110254-24692 | 1110254 | extract | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-1406434-26847 | 1406434 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1676170-29080 | 1676170 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1968673-10443 | 1968673 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2098187-25856 | 2098187 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2400188-26266 | 2400188 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2400635-6916 | 2400635 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2400779-10155 | 2400779 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-242796-32280 | 242796 | extract | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-2655346-8903 | 2655346 | gate_b.ys | 2.6 | last meaningful line 0.5 h ago (168234/168234 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2744551-22761 | 2744551 | gold_b.ys | 1.9 | last meaningful line 0.8 h ago (49511/49511 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3978724-17811 | 3978724 | extract | 4.9 | last meaningful line 4.9 h ago (1/1 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-666043-23482 | 666043 | extract | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | physloop-cong-dens | physloop-cong-dens | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | physloop-cong-halo | physloop-cong-halo | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | physloop-cong-widen_arm-3614597 | physloop-cong-widen_arm | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 7.8 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 7.8 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3916992 | col_h9_r1__t1 | tt_setup_repair | 1.1 | repair_TNS best 27944.7 last 27944.7 rows 425 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 4.7 | last meaningful line 0.2 h ago (606/606 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | otc-1124351-11109 | 1124351 | 18bc454024ff | 0.5 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | otc-1407868-18136 | 1407868 | 18bc454024ff | 0.4 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-1488697-13174 | 1488697 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | otc-1489990-27761 | 1489990 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc2 | otc-1536468-7803 | 1536468 | 18bc454024ff | 0.3 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-2050533-30046 | 2050533 | 18bc454024ff | 0.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-2126692-26940 | 2126692 | 18bc454024ff | 1.8 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | otc-2257930-25916 | 2257930 | 18bc454024ff | 1.8 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | otc-2309304-9625 | 2309304 | 18bc454024ff | 1.8 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | otc-2566367-16013 | 2566367 | 18bc454024ff | 1.7 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | otc-3261157-4326 | 3261157 | 18bc454024ff | 1.4 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | otc-4064247-14285 | 4064247 | 18bc454024ff | 1.0 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | otc-640898-30731 | 640898 | 18bc454024ff | 0.7 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | so_1737769_pg_8540 | so_1737769_pg_8540 | pg_check | 1.6 | last meaningful line 0.2 h ago (2016/2016 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | so_2313876_ff_82330 | so_2313876_ff_82330 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | so_2313876_tt_82330 | so_2313876_tt_82330 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t15_13 | tiles_tiles_r23_T_t15_13 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_16 | tiles_tiles_r23_T_t15_16 | drt | 0.4 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_2 | tiles_tiles_r23_T_t15_2 | drt | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_20 | tiles_tiles_r23_T_t15_20 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_23 | tiles_tiles_r23_T_t15_23 | drt | 0.3 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_6 | tiles_tiles_r23_T_t15_6 | drt | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_2 | tiles_tiles_r23_T_t16_2 | drt | 1.9 | last meaningful line 0.0 h ago (692/692 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t16_26 | tiles_tiles_r23_T_t16_26 | drt | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-768255 | cbf_q01 | 3_3_place_gp | 1.2 | overflow best 0.1582 last 0.1582 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-774849 | cbn_q01 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-2088306 | cbx_q10 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | 5_1_grt | 5.4 | last meaningful line 0.3 h ago (1175/1175 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.6 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 181195 last 181195 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 172405 last 172405 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | pregrt_ff_hold | 7.7 | repair_TNS best 31198.4 last 31198.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 7.9 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (1169/1169 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (1168/1168 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (1281/2286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (1167/1167 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-4182931 | hd_spn | 5_2_route | 4.6 | drt_violations best 19460 last 19460 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (11217/11217 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 6.1 | last meaningful line 0.8 h ago (1281/1282 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-1369410 | ot_s81_bftile__t1 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (1241/1242 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (171/171 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2482535 | sle_ctl | 3_4_place_resized | 2.9 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-2590597 | sle_su_c | 3_5_place_dp | 2.9 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-678974 | sle_su_l1 | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 2.8 | last meaningful line 0.2 h ago (254/254 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 2.8 | last meaningful line 0.2 h ago (255/255 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 2.6 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 54.1 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 2.7 | repair_TNS best 65281.4 last 65281.4 rows 29 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | so_2043602_ff_40186 | so_2043602_ff_40186 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_2043602_tt_40186 | so_2043602_tt_40186 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | diecomp-ft-hd_host_w-ff-2552455 | diecomp-ft-hd_host_w-ff | sta | 0.4 | last meaningful line 0.0 h ago (8028/8030 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | diecomp-ft-hd_lep0N-ff-2552387 | diecomp-ft-hd_lep0N-ff | sta | 0.4 | last meaningful line 0.0 h ago (6380/6382 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | diecomp-ft-hd_spn-ff-2552302 | diecomp-ft-hd_spn-ff | sta | 0.4 | last meaningful line 0.0 h ago (9076/9078 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 16.4 | last meaningful line 4.0 h ago (1293/2317 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 16.4 | last meaningful line 2.2 h ago (1293/2309 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 97653.3 last 97653.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 22543.3 last 22543.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 5668.52 last 5668.52 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 5668.52 last 5668.52 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 172405 last 172405 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 121200 last 121200 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | 5_1_grt | 7.4 | last meaningful line 0.2 h ago (1283/2289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 185946 last 185946 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 185946 last 185946 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | pregrt_ff_hold | 7.4 | repair_TNS best 148075 last 148075 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (3498/3523 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (3419/3419 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (2320/3336 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | 5_1_grt | 7.3 | repair_Remaining best 145765 last 145765 rows 6 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 14.1 | drt_violations best 114299 last 114299 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | 5_1_grt | 7.1 | last meaningful line 0.2 h ago (1279/2291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | 5_1_grt | 7.5 | repair_Remaining best 105713 last 105713 rows 49 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 8.2 | last meaningful line 0.3 h ago (320/322 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | 5_1_grt | 7.9 | last meaningful line 0.2 h ago (183/183 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 7.1 | repair_TNS best 270687 last 270687 rows 372 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 16.4 | drt_violations best 136017 last 136017 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t23-3345424 | ot_s81sl_leaf__t23 | 3_3_place_gp | 1.1 | overflow best 0.3133 last 0.5845 rows 89 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 15.8 | last meaningful line 0.5 h ago (299/300 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | 5_2_route | 15.5 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_2_route | 8.2 | drt_violations best 46187 last 46187 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 15.6 | drt_violations best 67672 last 67672 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | tt_setup_repair | 8.2 | repair_TNS best 48.246 last 48.246 rows 37 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | 5_1_grt | 16.2 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-4061534 | slw_su_c | 3_3_place_gp | 0.8 | overflow best 0.5386 last 0.5386 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2265580 | col_h10_r0_p1__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 181588 last 181588 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 106133 last 106133 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_2_route | 11.8 | last meaningful line 0.3 h ago (1284/1285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 219231 last 219231 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_2_route | 11.3 | drt_violations best 75145 last 75145 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 157329 last 157329 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | abstract_exact | 63.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 14.4 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.2 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 12.0 | last meaningful line 0.5 h ago (1289/2297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-1948518 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_2_route | 11.7 | last meaningful line 0.1 h ago (1287/1288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (1283/1284 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | hat_gate_before_TT | 7.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 33848 last 33848 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 104956 last 104956 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 7.1 | last meaningful line 1.0 h ago (318/1324 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | generate_abstract | 27.4 | last meaningful line 0.4 h ago (59/59 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (10220/10220 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | tt_setup_repair | 7.0 | repair_Violations best 1484 last 1484 rows 19 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | tt_setup_repair | 5.6 | repair_TNS best 14715.4 last 14715.4 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-1938063 | kv3_pv_v6n | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (7902/7902 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | postcts_gate_FF | 14.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3460092 | ot_s81sl_leaf__t12 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-2116633 | serdes__t14 | tt_setup_measure | 1.9 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-2280782 | slw_st_a_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6912/6912 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (6626/6626 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3135337 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.4681 last 0.4681 rows 21 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | otc-3988991-22324 | 3988991 | session | 0.1 | last meaningful line 0.1 h ago (1434/1434 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | diecomp-ft-hd_lep0N_w-tt-67413 | diecomp-ft-hd_lep0N_w-tt | - | 1.5 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 16.3 | last meaningful line 2.3 h ago (1289/2309 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 10.6 | repair_TNS best 79464 last 79464 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 10.7 | repair_TNS best 251721 last 251721 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 10.7 | repair_TNS best 122633 last 122633 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 15.3 | last meaningful line 2.0 h ago (1288/2311 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 16.4 | last meaningful line 0.2 h ago (1178/1178 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | 5_1_grt | 13.7 | last meaningful line 0.8 h ago (1287/2296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_1_grt | 10.6 | last meaningful line 0.5 h ago (1287/2297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 10.7 | repair_TNS best 66945.3 last 66945.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_1_grt | 10.7 | last meaningful line 1.3 h ago (1285/2309 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | tt_setup_repair | 1.1 | repair_TNS best 78772.1 last 78772.1 rows 289 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_2_route | 10.7 | last meaningful line 0.1 h ago (1276/1276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (1167/1167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 13.8 | drt_violations best 86273 last 86273 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (6363/6363 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | postcts_gate_TT | 16.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 13.8 | last meaningful line 2.8 h ago (280/1290 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | pregrt_ff_hold | 16.4 | repair_TNS best 128253 last 128253 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 16.3 | last meaningful line 0.5 h ago (1296/2874 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (7322/7322 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | postcts_gate_FF | 15.1 | last meaningful line -0.0 h ago (70897/70897 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 16.2 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_2_route | 15.0 | drt_violations best 57876 last 57876 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 72.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-1876519 | cbx_q10 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6087/6087 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-3562909 | col_h9_r0_p3__t1 | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (1287/2293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2228626 | col_h9_r0_p4__t1 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (1162/1162 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 13.3 | last meaningful line 0.5 h ago (2356/3533 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-4179628 | col_h9_r1__t1 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (1280/1280 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 13.3 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_LP__t2-1883216 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6112/6112 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_LP__t2-1887588 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5730/5730 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-glue-1384458 | glue | 3_3_place_gp | 1.0 | overflow best 0.2036 last 0.2036 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | pregrt_ff_hold | 1.6 | repair_Violations best 4372 last 4478 rows 53 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel2 | dpkit-sle_su_c-1747882 | sle_su_c | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-216681 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 1.2 | overflow best 0.3078 last 0.3078 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | otc-2391669-32071 | 2391669 | drt | 1.5 | last meaningful line 0.1 h ago (317/317 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 19.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1174440 | slw_su_l1 | postcts_gate_TT | 0.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc13 | dpkit-hd_lep0N_w-519219 | hd_lep0N_w | 5_1_grt | 14.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 14.0 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | 5_2_route | 5.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | postcts_gate_FF | 15.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 21.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 20.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_1_grt | 1.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 9.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 13.3 | drt_violations best 2249 last 13050 rows 18 | before-window best 21836, window best 2249 | PROGRESS: drt_violations improved 89.7 % in window |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1106187 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3482533 | col_h9_r0_p2__t1 | 5_1_grt | 15.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-870394 | serdes__t1 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 20.8 | drt_violations best 493 last 493 rows 16 | before-window best 45647, window best 493 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc13 | dpkit-slice_station__t26-951279 | slice_station__t26 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 9 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_st_a_v1__clb036e152-898509 | slw_st_a_v1 | 5_1_grt | 3.8 | grt_overflow best 0 last 1 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | qcfix-slwfe-cts | qcfix-slwfe-cts | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-cbx_q10__cl94a12200_h-869684 | cbx_q10 | tt_setup_repair | 1.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 15.6 | drt_violations best 75553 last 75553 rows 1 | before-window best 75553, window best 75553 | PROGRESS: drt_violations: active iteration at 32793 < best completed total 75553 (in-itera |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 19.5 | drt_violations best 224 last 224 rows 47 | before-window best 1985, window best 224 | PROGRESS: drt_violations improved 88.7 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | 5_1_grt | 7.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 164 last 188 rows 30 | before-window best 105920, window best 164 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | pregrt_ff_hold | 7.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | tt_setup_repair | 5.0 | repair_TNS best 0 last 0 rows 783 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 15.7 | drt_violations best 4 last 4 rows 35 | before-window best 89605, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | 5_1_grt | 5.1 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 21.3 | drt_violations best 837 last 837 rows 20 | before-window best 1038, window best 837 | PROGRESS: drt_violations improved 19.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | 5_1_grt | 7.5 | repair_TNS best 0 last 0 rows 4 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | tt_setup_repair_grt | 8.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t1__clb45db5be-2117914 | serdes__t1 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 16.0 | drt_violations best 95 last 95 rows 22 | before-window best 14494, window best 95 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 54.2 | last meaningful line 1.4 h ago (1518/1518 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 13.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 13.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 13.7 | drt_violations best 518 last 518 rows 10 | before-window best 129926, window best 518 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

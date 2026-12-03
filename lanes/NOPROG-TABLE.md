# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 26, 'UNSIGNABLE': 4, 'GRT-LABEL': 19, 'YOUNG': 170, 'NO-DATA': 2, 'KEEP': 6, 'EXCLUDED': 1, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 37.7 | repair_TNS best 33209.9 last 33209.9 rows 31 | before-window best 33798.9, window best 33209.9 | NO-PROGRESS: repair_TNS best 33209.9 vs 33798.9 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | pregrt_ff_hold | 4.2 | repair_TNS best 15708.9 last 15708.9 rows 1 | before-window best 15708.9, window best 15708.9 | NO-PROGRESS: repair_TNS best 15708.9 vs 15708.9 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 39.0 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | pregrt_ff_hold | 15.0 | repair_TNS best 312125 last 312125 rows 1 | before-window best 312125, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (K2 decides; never auto- |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 31.3 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2841859 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2874694 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2866732 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2492000 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 185946 last 185946 rows 1 | before-window best 185946, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 25.8 | drt_violations best 5 last 5 rows 51 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | CANCELLED |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 20.9 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2138760 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 148075 last 148075 rows 1 | before-window best 148075, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2361917 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1701729 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair_grt | 15.6 | repair_Viol best 2344 last 2344 rows 22 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -644.02 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2281978 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 176448 last 176448 rows 1 | before-window best 176448, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 226068 last 226068 rows 1 | before-window best 226068, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:62916 -> 10:62800 | UNSIGNABLE: GRT overflow flat: overflow 62916 at iteration 5 -> 62800 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | tt_setup_repair_grt | 16.6 | repair_Violations best 0 last 0 rows 49 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -311.29 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | pregrt_ff_hold | 2.7 | repair_TNS best 671401 last 671401 rows 1 | before-window best 671401, window best 671401 | NO-PROGRESS: repair_TNS best 671401 vs 671401 before window: < 2 % in 2.5 h | REPORT-ONLY: lane-own kit (S81-S6 decides; never a |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 20.9 | last meaningful line 20.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | pregrt_ff_hold | 10.9 | repair_TNS best 59633.2 last 59633.2 rows 1 | before-window best 59633.2, window best 59633.2 | NO-PROGRESS: repair_TNS best 59633.2 vs 59633.2 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | tt_setup_repair_grt | 23.2 | repair_Violations best 0 last 0 rows 58 | before-window best 0, window best - | NO-PROGRESS: no new repair_Violations row in 6 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 39.5 | last meaningful line 22.2 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 24.7 | repair_Viol best 507 last 507 rows 50 | before-window best 507, window best 507 | NO-PROGRESS: repair_Viol best 507 vs 507 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 24.7 | last meaningful line 22.0 h ago (281/1351 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 24.7 | last meaningful line 9.3 h ago (287/1350 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 24.6 | last meaningful line 21.3 h ago (282/1334 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 27.7 | last meaningful line 20.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 27.6 | last meaningful line 20.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | 5_1_grt | 9.0 | grt rounds 5 overflow 5:109195 -> 10:2088 -> 15:1771 -> 20:1767 -> 25:2176 | GRT-LABEL: DESIGN-FAIL: overflow 2088 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | 5_1_grt | 9.2 | grt rounds 4 overflow 5:110369 -> 10:2266 -> 15:1842 -> 20:1853 | GRT-LABEL: DESIGN-FAIL: overflow 2266 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 13.7 | grt rounds 2 overflow 5:39298 -> 10:40610 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | 5_1_grt | 10.0 | grt rounds 5 overflow 5:109853 -> 10:2119 -> 15:1765 -> 20:1788 -> 25:2309 | GRT-LABEL: DESIGN-FAIL: overflow 2119 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 10.3 | grt rounds 2 overflow 5:59424 -> 10:37097 | GRT-LABEL: DESIGN-FAIL: overflow 37097 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 16.7 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:45898 -> 10:31310 | GRT-LABEL: DESIGN-FAIL: overflow 31310 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | 5_1_grt | 8.3 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 11.4 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 34.7 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 21.2 | grt rounds 7 overflow 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 9.3 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.5 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 10.7 | grt rounds 2 overflow 5:37030 -> 10:35364 | GRT-LABEL: DESIGN-FAIL: overflow 35364 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 12.9 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 6.3 | grt rounds 2 overflow 5:75926 -> 10:40619 | GRT-LABEL: DESIGN-FAIL: overflow 40619 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 9.9 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | 5_2_route | 7.6 | drt_violations best 65247 last 65247 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | tt_setup_repair | 4.8 | repair_TNS best 9355 last 9355 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3715902 | col_h10_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1261094 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.1 h ago (70/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv697f40c9-919981 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-4092435 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2092403 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4179972 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_2_route | 12.7 | drt_violations best 207 last 207 rows 23 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | 5_2_route | 8.1 | drt_violations best 22190 last 22190 rows 2 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-900315 | kv3_pv_v1e | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8103/8103 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | tt_setup_repair | 5.1 | repair_TNS best 16224.5 last 16224.5 rows 360 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (9737/9737 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | pregrt_ff_hold | 3.7 | repair_TNS best 18359.6 last 18359.6 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2024373 | ot_s81sl_leaf__t6 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1137972 | serdes__t16 | 5_1_grt | 4.3 | repair_TNS best 364.229 last 364.229 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_2_route | 13.2 | drt_violations best 32739 last 32739 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 8.9 | drt_violations best 7 last 7 rows 35 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 6.9 | last meaningful line 5.8 h ago (69/69 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 6.8 | last meaningful line 5.3 h ago (84/84 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.8 | last meaningful line 5.5 h ago (69/69 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | 5_2_route | 9.6 | drt_violations best 98720 last 98720 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (2323/2381 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (1283/1285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_2_route | 10.2 | drt_violations best 71767 last 71767 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 11.6 | last meaningful line 4.0 h ago (1289/2331 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 11.3 | last meaningful line 3.2 h ago (1288/2315 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 61766 last 61766 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_2_route | 10.3 | drt_violations best 23082 last 23082 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 1562 last 1562 rows 6 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 6.2 | last meaningful line 0.5 h ago (277/1284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-2160544 | eng__t1 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 10.5 | last meaningful line 0.3 h ago (283/1287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 10.2 | last meaningful line 0.5 h ago (288/1292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-1850936 | ot_s81sl_kv_leaf__t4 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.245 last 0.245 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 11.2 | drt_violations best 28130 last 28130 rows 2 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 11.1 | drt_violations best 21657 last 21657 rows 3 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-1751049 | ot_s81sl_leaf__t34 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-1847947 | ot_s81sl_leaf__t35 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-1915815 | ot_s81sl_leaf__t46 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8685 last 0.8685 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1748405 | ot_s81sl_leaf__t70 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 10.3 | drt_violations best 9714 last 9714 rows 8 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | otc-2230865-5877 | 2230865 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.8 h ago (70/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1304423 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 1.5 h ago (70/101 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-593779 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 1.8 h ago (70/103 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (3469/3475 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3050576 | col_h9_r0_p2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1586223 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3690430 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_Violations best 77 last 77 rows 19 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1121212 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1119301 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1125229 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-162604 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3992039 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 21149.9 last 21149.9 rows 98 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-597336 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 130898 last 130898 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1588913 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3108173 | col_h9_r1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5324/5324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | 5_2_route | 8.5 | drt_violations best 112713 last 112713 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 14251.7 last 14251.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | 5_2_route | 7.2 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (1290/1291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | tt_setup_repair | 7.2 | repair_TNS best 229.554 last 229.554 rows 295 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-604435 | kv3_pv_v6n | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7924/7924 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | postcts_gate_FF | 1.4 | last meaningful line 0.0 h ago (2833/2833 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | abstract_exact | 17.7 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | postcts_gate_TT | 7.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (1314/2113 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | so_3507767_ff_46030 | so_3507767_ff_46030 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | so_3507767_tt_46030 | so_3507767_tt_46030 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-bk_sel__t2-2930891 | bk_sel__t2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7346/7346 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_1_grt | 11.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_1_grt | 10.5 | last meaningful line 0.0 h ago (1174/1174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 12.7 | last meaningful line 0.1 h ago (1177/1177 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3387682 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 109328 last 109328 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 9837 last 9837 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 629.394 last 629.394 rows 7 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_2_route | 10.8 | drt_violations best 58941 last 58941 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 111518 last 111518 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 5_2_route | 9.9 | drt_violations best 106109 last 106109 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 10.5 | last meaningful line 1.0 h ago (284/1291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 10.7 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | postcts_gate_FF | 9.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3183724 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.0 | overflow best 0.2983 last 0.4782 rows 1077 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | ap-ageom-s13eng2-base-grt-2033467 | ap-ageom-s13eng2-base-grt | grt | 1.2 | last meaningful line 1.0 h ago (45/68 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 10.0 | last meaningful line 1.3 h ago (273/1283 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 19.1 | last meaningful line 0.7 h ago (2358/3513 lines) | YOUNG: evidence 4.1 h < 6 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_2_route | 10.4 | drt_violations best 20655 last 20655 rows 3 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 5_2_route | 10.7 | drt_violations best 72106 last 72106 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | tt_setup_measure_grt | 4.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 11.3 | last meaningful line 3.5 h ago (1289/2329 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2521445 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-1656477 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_TNS best 16560.4 last 16560.4 rows 102 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3362976 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3191141 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-1620887 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_Violations best 106 last 106 rows 20 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3286175 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1618734 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_TNS best 39993.1 last 39993.1 rows 33 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3061493 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 2613 last 2613 rows 4 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | 5_2_route | 10.6 | drt_violations best 9811 last 9811 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 5_2_route | 14.1 | drt_violations best 7691 last 7691 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | postcts_gate_TT | 13.1 | last meaningful line 0.2 h ago (2055/2055 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_2_route | 13.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3490461 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.6 | repair_Viol best 4315 last 4315 rows 517 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-363132 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3839870 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.4 | overflow best 0.6648 last 0.6663 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3276799 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.3179 last 0.3376 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3705385 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8426 last 0.8876 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-550754 | svc_hi_dsdv_svc_rs__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3978817 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.4 | repair_Viol best 4328 last 4328 rows 907 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3717786 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.5 | repair_Viol best 4323 last 4323 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.3373 last 0.3373 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 5.7 | last meaningful line 4.3 h ago (69/69 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-base-2845427 | eco2-base | signoff | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-674799-1492 | 674799 | signoff | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-1300963 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.4 | overflow best 0.4189 last 0.4189 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (628/628 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.8 h ago (70/95 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 30.4 | drt_violations best 519889 last 519889 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (771/771 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7025/7025 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3033656 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2540780 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 56716.5 last 56716.5 rows 521 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1539537 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.521 last 0.521 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2422422 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24116.6 last 24116.6 rows 472 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3842114 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 168354 last 168354 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2069444 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 24096.9 last 24096.9 rows 621 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-951250 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3303143 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 53267.4 last 53267.4 rows 224 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2259519 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 42957.4 last 42957.4 rows 632 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1458898 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3968 last 0.4151 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 88263.9 last 88263.9 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 5_1_grt | 12.4 | last meaningful line 0.3 h ago (294/296 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 9.8 | repair_Violations best 105626 last 105669 rows 54 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 10.2 | repair_TNS best 94689.5 last 94689.5 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3638/3639 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-870311 | kv3_pv_v3e | 3_3_place_gp | 0.7 | last meaningful line -0.0 h ago (353/353 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7e-1628382 | kv3_pv_v7e | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1409223 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 10.8 | drt_violations best 372 last 372 rows 15 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-3839033 | ot_s81sl_leaf__t32 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6752/6752 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-3210645 | ot_s81sl_leaf__t33 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (9957/9957 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 5_2_route | 10.9 | drt_violations best 94235 last 94235 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | abstract_exact | 18.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-2530391 | serdes__t16 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 5_2_route | 10.9 | drt_violations best 63742 last 63742 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 13.5 | drt_violations best 177323 last 177323 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_2_route | 10.7 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_2_route | 11.2 | drt_violations best 68078 last 68078 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 95109 last 95109 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | tt_setup_repair | 7.3 | repair_TNS best 2183.67 last 2183.67 rows 136 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 12.1 | drt_violations best 132963 last 132963 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 10.2 | drt_violations best 35558 last 35558 rows 3 | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 14.4 | last meaningful line 1.0 h ago (284/1293 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 22.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 29.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 17.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 23.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | eco2-base-2520338 | eco2-base | - | 1.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-4093522 | kv3_pc_v1 | 3_3_place_gp | 1.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | 4_1_cts | 6.4 | last meaningful line 0.1 h ago (16778/16778 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 5_1_grt | 11.8 | last meaningful line 6.0 h ago (1287/2327 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_1_grt | 11.7 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 14.4 | last meaningful line 0.0 h ago (898/898 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 15.0 | drt_violations best 81 last 81 rows 55 | before-window best 102, window best 81 | PROGRESS: drt_violations improved 20.6 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 10.6 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 14.0 | repair_Remaining best 116259 last 116259 rows 92 | before-window best 207259, window best 116259 | PROGRESS: repair_Remaining improved 43.9 % in window |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.3 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-2439671 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 29.0 | drt_violations best 474 last 474 rows 22 | before-window best 1146, window best 474 | PROGRESS: drt_violations improved 58.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2832108 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-2824493 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 31.7 | drt_violations best 2207 last 2207 rows 21 | before-window best 4261, window best 2207 | PROGRESS: drt_violations improved 48.2 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | 5_1_grt | 5.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 25.7 | drt_violations best 5 last 5 rows 51 | before-window best 6, window best 5 | PROGRESS: drt_violations improved 16.7 % in window |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 3_5_place_dp | 1.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-1451301 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 31.0 | drt_violations best 62 last 62 rows 23 | before-window best 1133, window best 62 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 15.2 | drt_violations best 1 last 1 rows 51 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3912090 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-4075652 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 2.8 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-287466 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 4_1_cts | 16.1 | last meaningful line 0.2 h ago (9647/9647 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 22.4 | drt_violations best 2 last 2 rows 52 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 22.7 | drt_violations best 9094 last 9094 rows 2 | before-window best 66698, window best 9094 | PROGRESS: drt_violations improved 86.4 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 13.9 | drt_violations best 11 last 11 rows 42 | before-window best 129926, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 24.7 | drt_violations best 9829 last 9829 rows 5 | before-window best 252745, window best 9829 | PROGRESS: drt_violations improved 96.1 % in window |  |

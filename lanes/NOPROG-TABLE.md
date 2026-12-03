# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 17:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 26, 'UNSIGNABLE': 6, 'GRT-LABEL': 21, 'YOUNG': 167, 'NO-DATA': 1, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-4092435 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4179972 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4-869750 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 7.4 | last meaningful line 6.3 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-1004035 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.3 | last meaningful line 6.0 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 39.8 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1121212 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1125229 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-162604 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1588913 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 31.8 | grt rounds 8 overflow 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 | UNSIGNABLE: GRT overflow flat: overflow 2699 at iteration 35 -> 2867 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2874694 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2866732 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2735548 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 26.2 | drt_violations best 5 last 5 rows 51 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | CANCELLED |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 21.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-2138760 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 148075 last 148075 rows 1 | before-window best 148075, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2361917 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1701729 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | CANCELLED |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair_grt | 15.8 | repair_Viol best 2340 last 2340 rows 36 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -644.02 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3033656 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 120931 last 120931 rows 1 | before-window best 120931, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2082495 | col_h9_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 226068 last 226068 rows 1 | before-window best 226068, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 14.4 | grt rounds 2 overflow 5:62916 -> 10:62800 | UNSIGNABLE: GRT overflow flat: overflow 62916 at iteration 5 -> 62800 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | tt_setup_repair_grt | 17.1 | repair_Violations best 0 last 0 rows 49 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -311.29 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:28604 -> 10:28143 | UNSIGNABLE: GRT overflow flat: overflow 28604 at iteration 5 -> 28143 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 21.4 | last meaningful line 20.0 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 40.0 | last meaningful line 22.2 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | tt_setup_repair_grt | 25.2 | last meaningful line 0.0 h ago (45/45 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -300.39 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 25.2 | last meaningful line 22.4 h ago (281/1351 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 25.2 | last meaningful line 9.8 h ago (287/1351 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 25.1 | last meaningful line 21.7 h ago (282/1335 lines) | NO-PROGRESS: no new non-iteration log line for 21.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 28.2 | last meaningful line 20.1 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 28.1 | last meaningful line 20.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1875867 | col_h9_r0_p3__t1 | 5_1_grt | 9.5 | grt rounds 5 overflow 5:109195 -> 10:2088 -> 15:1771 -> 20:1767 -> 25:2176 | GRT-LABEL: DESIGN-FAIL: overflow 2088 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-1545624 | col_h9_r0_p3__t1 | 5_1_grt | 9.7 | grt rounds 5 overflow 5:110369 -> 10:2266 -> 15:1842 -> 20:1853 -> 25:2258 | GRT-LABEL: DESIGN-FAIL: overflow 2266 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 6.9 | grt rounds 2 overflow 5:22446 -> 10:7196 | GRT-LABEL: DESIGN-FAIL: overflow 7196 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 11.0 | grt rounds 2 overflow 5:59424 -> 10:37097 | GRT-LABEL: DESIGN-FAIL: overflow 37097 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 17.2 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:45898 -> 10:31310 | GRT-LABEL: DESIGN-FAIL: overflow 31310 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2083144 | kv3_pve | 5_1_grt | 8.8 | grt rounds 2 overflow 5:72982 -> 10:38306 | GRT-LABEL: DESIGN-FAIL: overflow 38306 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 11.9 | grt rounds 2 overflow 5:73412 -> 10:49154 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_1_grt | 10.3 | grt rounds 2 overflow 5:47839 -> 10:25654 | GRT-LABEL: DESIGN-FAIL: overflow 25654 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 35.0 | grt rounds 7 overflow 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 21.4 | grt rounds 7 overflow 10:3677 -> 15:2547 -> 20:2390 -> 25:2056 -> 30:1033 -> 35:807 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 9.5 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: overflow 42659 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:37030 -> 10:35364 | GRT-LABEL: DESIGN-FAIL: overflow 35364 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 5_1_grt | 13.4 | grt rounds 2 overflow 5:61454 -> 10:44037 | GRT-LABEL: DESIGN-FAIL: overflow 44037 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:20029 -> 10:9057 | GRT-LABEL: DESIGN-FAIL: overflow 9057 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 6.8 | grt rounds 2 overflow 5:75926 -> 10:40619 | GRT-LABEL: DESIGN-FAIL: overflow 40619 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 14.9 | grt rounds 2 overflow 5:33923 -> 10:29543 | GRT-LABEL: DESIGN-FAIL: overflow 29543 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-3923573 | cbf_q01 | 5_2_route | 8.1 | drt_violations best 7055 last 7055 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3915781 | cbn_q01 | 5_2_route | 8.1 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 103236 last 103236 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3715902 | col_h10_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1261094 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.6 h ago (70/89 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv697f40c9-919981 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2092403 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2975882 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4561 last 0.4575 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-3117491 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 11527.3 last 11527.3 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | 5_2_route | 13.2 | drt_violations best 199 last 210 rows 41 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-3194159 | col_h9_r2__t1 | 5_2_route | 8.6 | drt_violations best 966 last 966 rows 5 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | hat_gate_after_FF | 14.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-900315 | kv3_pv_v1e | tt_setup_repair | 1.8 | repair_TNS best 2058.91 last 2058.91 rows 158 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2n-4059969 | kv3_pv_v2n | tt_setup_repair | 5.6 | repair_TNS best 1531.84 last 1531.84 rows 573 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | tt_setup_repair | 4.1 | repair_TNS best 4154.02 last 4154.02 rows 92 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-2024373 | ot_s81sl_leaf__t6 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (10531/10531 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (285/287 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | tt_setup_repair | 6.9 | repair_TNS best 45659.2 last 45659.2 rows 847 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_2_route | 13.7 | drt_violations best 82 last 82 rows 7 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2008845 | sle_st_a_v2 | 5_2_route | 9.4 | drt_violations best 6 last 6 rows 43 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1088400 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 7.3 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | 5_2_route | 10.3 | drt_violations best 98720 last 98720 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2372585 | col_h10_r1__t1 | 5_1_grt | 6.9 | last meaningful line 0.9 h ago (2323/3411 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1694097 | col_h10_r1__t1 | 5_1_grt | 7.3 | repair_Remaining best 155438 last 155438 rows 55 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 5_2_route | 10.9 | drt_violations best 16778 last 16778 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 12.4 | last meaningful line 4.7 h ago (1289/2337 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 12.0 | last meaningful line 4.0 h ago (1288/2321 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 12.5 | repair_Violations best 198 last 336 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 61766 last 61766 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 166 last 205 rows 18 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 5_2_route | 12.5 | drt_violations best 245 last 245 rows 16 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 15.7 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 11.3 | last meaningful line 1.0 h ago (283/1290 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 11.0 | last meaningful line 1.3 h ago (288/1294 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-1850936 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 1.0 | overflow best 0.298 last 0.4309 rows 200 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-1751049 | ot_s81sl_leaf__t34 | 3_3_place_gp | 1.1 | overflow best 0.3075 last 0.5476 rows 189 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-1915815 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.0 | overflow best 0.3122 last 0.6073 rows 87 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-1748405 | ot_s81sl_leaf__t70 | 3_3_place_gp | 1.1 | overflow best 0.3027 last 0.3866 rows 118 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t23_3 | tiles_head_r21_native_tiles_t23_3 | drt | 0.3 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (70/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-460511 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 1.3 h ago (70/92 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1304423 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.0 h ago (70/101 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1106261 | col_h10_r2__t1 | 5_2_route | 5.1 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3050576 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | tt_setup_repair | 2.8 | repair_TNS best 4190.38 last 4190.38 rows 105 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-2439671 | col_h9_r0_p5__t1 | tt_setup_repair | 2.7 | repair_TNS best 117774 last 117774 rows 90 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1586223 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3690430 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1119301 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2832108 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/91 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-2824493 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3992039 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-597336 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 32922.6 last 32922.6 rows 307 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3108173 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-593893 | col_h9_r2__t1 | 5_2_route | 9.0 | drt_violations best 112713 last 112713 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-417754 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 56222 last 56222 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-691111 | col_h9_r2__t1 | 5_2_route | 7.7 | drt_violations best 101527 last 101527 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-436252 | col_h9_r2__t1 | 5_2_route | 7.8 | drt_violations best 99934 last 99934 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-354107 | col_h9_r2__t1 | 5_2_route | 7.9 | drt_violations best 106109 last 106109 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 2.1 | last meaningful line 0.3 h ago (309/1314 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-604435 | kv3_pv_v6n | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (8032/8032 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 1.9 | last meaningful line 0.0 h ago (1263/1263 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | abstract_exact | 18.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl05696ed1-449291 | sle_hc0 | postcts_gate_TT | 7.8 | last meaningful line 0.0 h ago (803/803 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 5_1_grt | 8.1 | last meaningful line 0.1 h ago (2186/2240 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_1_grt | 11.0 | last meaningful line 0.0 h ago (1289/1290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_1_grt | 13.2 | last meaningful line 0.5 h ago (1288/2295 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1077016 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 493 last 518 rows 17 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3387682 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 109328 last 109328 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2797138 | col_h9_r2__t1 | tt_setup_repair_grt | 5.8 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 6021 last 6021 rows 3 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 73441.5 last 73441.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 7479 last 7479 rows 3 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | 5_2_route | 13.3 | drt_violations best 27651 last 27651 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 5_2_route | 10.4 | drt_violations best 106109 last 106109 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 11.0 | last meaningful line 1.5 h ago (284/1292 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 11.2 | drt_violations best 239535 last 239535 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | postcts_gate_FF | 9.8 | last meaningful line -0.0 h ago (12952/12952 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3183724 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.5 | overflow best 0.2983 last 0.4775 rows 1212 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | ap-ageom-s13eng2-base-grt-2033467 | ap-ageom-s13eng2-base-grt | grt | 1.5 | last meaningful line 1.3 h ago (45/70 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ap-ageom-s13eng2-new-grt-805904 | ap-ageom-s13eng2-new-grt | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 19.3 | last meaningful line 1.0 h ago (2358/3559 lines) | YOUNG: evidence 4.3 h < 6 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 5_2_route | 10.7 | drt_violations best 8452 last 8452 rows 4 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 5_2_route | 11.0 | drt_violations best 72106 last 72106 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2198081 | col_h10_r2__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (1169/1169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-1451301 | col_h9_r0_p1__t1 | tt_setup_repair | 3.6 | repair_Remaining best 288492 last 288492 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 11.6 | last meaningful line 3.7 h ago (1289/2330 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-788896 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.2 | overflow best 0.4136 last 0.4166 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2521445 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-1656477 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_Violations best 301 last 301 rows 17 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3362976 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3191141 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-1620887 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3286175 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1618734 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 11496.3 last 11496.3 rows 161 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3061493 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 1057 last 1057 rows 6 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | 5_2_route | 10.8 | drt_violations best 9811 last 9811 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 5_2_route | 14.4 | drt_violations best 4355 last 4355 rows 3 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | postcts_gate_TT | 13.4 | last meaningful line -0.0 h ago (88809/88809 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 5_2_route | 13.3 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3490461 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4315 last 4315 rows 1287 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-363132 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3839870 | svc_hi_dsdv_svc_rs__t1_rs | 3_3_place_gp | 0.7 | overflow best 0.2782 last 0.2782 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3276799 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 0.9 | overflow best 0.6365 last 0.6365 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3705385 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.2144 last 0.2144 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-550754 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.3 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3978817 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-3717786 | svc_hi_dsdv_svc_rs__t3 | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (598/598 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8972 last 0.9294 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_3_place_gp | 0.9 | overflow best 0.7387 last 0.7467 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3995492 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 6.0 | last meaningful line 4.5 h ago (69/69 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.9 | overflow best 0.8538 last 0.8575 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-2845427 | eco2-base | signoff | 1.1 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-674799-1492 | 674799 | signoff | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-1461376 | col_h10_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (1826/1826 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3535511 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 1.3 h ago (70/118 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1731525 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 | repair_Viol best 357 last 357 rows 307 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 30.9 | drt_violations best 519889 last 519889 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1400446 | col_h9_r0_p2__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6651/6651 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-875711 | col_h9_r0_p3__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7369/7369 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2540780 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 53714.4 last 53714.4 rows 826 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3912090 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 53924.1 last 53924.1 rows 221 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2422422 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 2238.34 last 2238.34 rows 179 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3842114 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 66405 last 66405 rows 295 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2069444 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-4075652 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 80920.9 last 80920.9 rows 150 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3303143 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 27696.9 last 27696.9 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2259519 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 11355.4 last 11355.4 rows 151 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2444444 | col_h9_r1__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2242509 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.2 h ago (1279/2287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 6674 last 6674 rows 5 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 5_1_grt | 12.9 | last meaningful line 0.8 h ago (294/1299 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | pregrt_ff_hold | 10.3 | repair_Violations best 105500 last 105500 rows 103 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 10.7 | repair_Violations best 113751 last 113751 rows 38 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | tt_setup_repair | 0.6 | repair_Viol best 268 last 268 rows 17 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3e-870311 | kv3_pv_v3e | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7e-1628382 | kv3_pv_v7e | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6182 last 0.6182 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1409223 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5439/5440 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-3839033 | ot_s81sl_leaf__t32 | tt_setup_repair | 2.0 | repair_Violations best 75 last 79 rows 48 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-3210645 | ot_s81sl_leaf__t33 | tt_setup_repair | 2.4 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-2003284 | ot_s81sl_leaf__t69 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 5_2_route | 11.4 | drt_violations best 94235 last 94235 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | abstract_exact | 19.4 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t16-2530391 | serdes__t16 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (282/1292 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-538185 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.4 | last meaningful line 0.3 h ago (81/81 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t22_3 | tiles_head_r21_native_tiles_t22_3 | drt | 0.3 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t7_12 | tiles_head_r21_native_tiles_t7_12 | drt | 0.0 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 5_2_route | 11.4 | drt_violations best 63742 last 63742 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 5_2_route | 11.2 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-287466 | col_h10_r0_p4__t1 | tt_setup_repair | 3.7 | repair_TNS best 2424.72 last 2424.72 rows 69 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 5_2_route | 11.7 | drt_violations best 68078 last 68078 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 5_2_route | 12.6 | drt_violations best 95109 last 95109 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | tt_setup_repair | 16.6 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | tt_setup_repair | 7.8 | repair_TNS best 800.103 last 800.103 rows 236 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 12.6 | drt_violations best 132963 last 132963 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 10.7 | drt_violations best 18861 last 18861 rows 4 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | hat_gate_before_FF | 23.7 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 22.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 29.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 18.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 23.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | eco2-base-2520338 | eco2-base | - | 2.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2642778 | col_h9_r2__t1 | 5_1_grt | 4.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-2297827 | col_h10_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-4093522 | kv3_pc_v1 | 3_4_place_resized | 1.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 38.2 | repair_TNS best 32266.1 last 32266.1 rows 39 | before-window best 33798.9, window best 32266.1 | PROGRESS: repair_TNS improved 4.5 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t16-1137972 | serdes__t16 | 5_1_grt | 4.8 | repair_TNS best 0 last 0 rows 11 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.2 | last meaningful line 0.0 h ago (976/976 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 11.9 | drt_violations best 3431 last 3431 rows 6 | before-window best 115472, window best 3431 | PROGRESS: drt_violations improved 97.0 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 11.9 | drt_violations best 1437 last 1437 rows 8 | before-window best 128510, window best 1437 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 15.8 | drt_violations best 81 last 81 rows 55 | before-window best 85, window best 81 | PROGRESS: drt_violations improved 4.7 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3050006 | ot_s81sl_leaf__t70 | tt_setup_repair_grt | 6.5 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 11.1 | drt_violations best 8025 last 8025 rows 10 | before-window best 109865, window best 8025 | PROGRESS: drt_violations improved 92.7 % in window |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_2_route | 11.4 | drt_violations best 2 last 2 rows 51 | before-window best 132973, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_1_grt | 14.5 | repair_Remaining best 93259 last 93259 rows 115 | before-window best 207259, window best 93259 | PROGRESS: repair_Remaining improved 55.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-593779 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 29.5 | drt_violations best 474 last 474 rows 22 | before-window best 1038, window best 474 | PROGRESS: drt_violations improved 54.3 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-179880 | col_h9_r2__t1 | pregrt_ff_hold | 5.6 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_pv_v12e-690832 | kv3_pv_v12e | tt_setup_repair | 7.7 | repair_TNS best 0 last 0 rows 408 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 32.2 | drt_violations best 2207 last 2207 rows 21 | before-window best 4261, window best 2207 | PROGRESS: drt_violations improved 48.2 % in window |  |
| epyc7 | dpkit-bk_sel__t2-2930891 | bk_sel__t2 | tt_setup_repair | 1.8 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_1_grt | 11.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 31.3 | drt_violations best 62 last 62 rows 23 | before-window best 1133, window best 62 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_2_route | 15.4 | drt_violations best 1 last 1 rows 51 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-951250 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 3.3 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 5_2_route | 11.3 | drt_violations best 267 last 401 rows 18 | before-window best 85991, window best 267 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 14.0 | drt_violations best 177323 last 177323 rows 1 | before-window best 177323, window best 177323 | PROGRESS: drt_violations: active iteration at 105106 < best completed total 177323 (in-ite |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 22.9 | drt_violations best 2 last 2 rows 52 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_2_route | 23.2 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_2_route | 14.4 | drt_violations best 11 last 11 rows 42 | before-window best 129926, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 25.2 | drt_violations best 7864 last 7864 rows 8 | before-window best 252745, window best 7864 | PROGRESS: drt_violations improved 96.9 % in window |  |

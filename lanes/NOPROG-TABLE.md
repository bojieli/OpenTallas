# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 08:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 21, 'GRT-LABEL': 20, 'YOUNG': 208, 'NO-DATA': 10, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 16.8 | drt_violations best 1 last 1 rows 51 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | pregrt_ff_hold | 9.9 | repair_TNS best 125213 last 125213 rows 1 | before-window best 125213, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 18.9 | last meaningful line 15.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 30.0 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 102895 last 102895 rows 1 | before-window best 102895, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | pregrt_ff_hold | 10.9 | repair_TNS best 61035.7 last 61035.7 rows 1 | before-window best 61035.7, window best 61035.7 | NO-PROGRESS: repair_TNS best 61035.7 vs 61035.7 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 15.9 | drt_violations best 2 last 2 rows 54 | before-window best 2, window best 2 | NO-PROGRESS: drt_violations best 2 vs 2 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 11.6 | last meaningful line 11.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 11.9 | last meaningful line 11.5 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 132581 last 132581 rows 1 | before-window best 132581, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 118327 last 118327 rows 1 | before-window best 118327, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 83550.7 last 83550.7 rows 1 | before-window best 83550.7, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 30.2 | last meaningful line 21.1 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 15.4 | last meaningful line 10.7 h ago (285/1325 lines) | NO-PROGRESS: no new non-iteration log line for 10.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 15.4 | last meaningful line 12.7 h ago (281/1337 lines) | NO-PROGRESS: no new non-iteration log line for 12.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 15.4 | last meaningful line 11.7 h ago (282/1321 lines) | NO-PROGRESS: no new non-iteration log line for 11.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 18.5 | last meaningful line 15.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 15.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 18.3 | last meaningful line 15.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 4.4 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 5_1_grt | 5.6 | grt rounds 2 overflow 5:2201 -> 10:1873 | GRT-LABEL: DESIGN-FAIL: overflow 1873 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 30.7 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:69053 -> 10:48473 | GRT-LABEL: DESIGN-FAIL: overflow 48473 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 11.6 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 7.4 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 22.1 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 25.2 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:3581 -> 10:1856 | GRT-LABEL: DESIGN-FAIL: overflow 1856 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 11.7 | grt rounds 4 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 12.9 | grt rounds 4 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 12.4 | grt rounds 2 overflow 5:19491 -> 10:10498 | GRT-LABEL: DESIGN-FAIL: overflow 10498 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 22.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:17494 -> 10:16537 | GRT-LABEL: DESIGN-FAIL: overflow 16537 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_1_grt | 1.4 | grt rounds 2 overflow 5:22239 -> 10:16144 | GRT-LABEL: DESIGN-FAIL: overflow 16144 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 9.7 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_1_grt | 4.3 | grt rounds 2 overflow 5:32364 -> 10:1800 | GRT-LABEL: DESIGN-FAIL: overflow 1800 at round 10 > 1000 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:81095 -> 10:23971 | GRT-LABEL: DESIGN-FAIL: overflow 23971 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-1275673 | col_h10_r2__t1 | 4_1_cts | 0.1 | repair_Violations best 22 last 22 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | merged_gds_drc | 13.6 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-7056 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3337866 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 52485.7 last 52485.7 rows 215 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3471036 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 25635.5 last 25635.5 rows 227 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 232447 last 232447 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | tt_setup_repair | 1.5 | repair_TNS best 297634 last 297634 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 10.9 | drt_violations best 177099 last 177099 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (10247/10247 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 13.0 | repair_Violations best 133 last 133 rows 151 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-342926 | serdes__t3 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (297/1304 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (2115/2121 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | postcts_gate_TT | 3.4 | last meaningful line 0.0 h ago (39465/39465 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | abstract_exact | 13.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-950689-2927 | 950689 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1451448 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6647/6647 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8477/8477 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 24971 last 24971 rows 340 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7433/7433 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1996554 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 0.8 h ago (72/84 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | tt_setup_repair | 2.7 | repair_TNS best 12899.7 last 12899.7 rows 99 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6578/6578 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-1721813 | col_h9_r0_p3__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4049157 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 24096.9 last 24096.9 rows 606 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1224632 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-949447 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/94 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 10032.6 last 10032.6 rows 64 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-582343 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1231460 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-807881 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 5125.41 last 5125.41 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 176932 last 176932 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 8.5 | last meaningful line 4.3 h ago (47/47 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | tt_setup_repair | 5.2 | repair_TNS best 3028.2 last 3028.2 rows 60 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 6.0 | repair_TNS best 6396.98 last 6396.98 rows 1306 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (7058/7058 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-923466 | kv3_pv_v4ne | 3_3_place_gp | 1.0 | overflow best 0.0992 last 0.0992 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (7783/7783 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (9209/9210 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.4 | last meaningful line 0.0 h ago (1224/1224 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.2 | repair_Violations best 68244 last 68244 rows 3 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 6.0 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-3074442 | ot_s81sl_leaf__t52 | tt_setup_repair | 2.1 | repair_Remaining best 213572 last 213572 rows 74 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | pregrt_ff_hold | 2.2 | repair_TNS best 671401 last 671401 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | 5_1_grt | 3.4 | last meaningful line 0.7 h ago (277/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3086742 | ot_s81sl_leaf__t70 | tt_setup_repair | 2.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (1319/2041 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (274/1278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (1652/1700 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.9 | overflow best 0.2983 last 0.4686 rows 1210 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-902345 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.2 | last meaningful line 1.8 h ago (80/80 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 5_2_route | 6.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t12_2 | tiles_head_r21_native_tiles_t12_2 | drt | 0.9 | last meaningful line 0.0 h ago (681/681 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | 5_2_route | 5.2 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 5_2_route | 5.2 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 40803.5 last 40803.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | tt_setup_repair | 4.7 | repair_TNS best 18634.9 last 18634.9 rows 320 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | 5_2_route | 5.2 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | hat_gate_after_FF | 5.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (1292/1293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 5_2_route | 7.4 | drt_violations best 105411 last 105411 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | postcts_gate_TT | 11.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | tt_setup_repair | 5.2 | repair_TNS best 3987.06 last 3987.06 rows 129 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | tt_setup_repair_grt | 8.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_2_route | 15.4 | drt_violations best 84494 last 84494 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | abstract_exact | 13.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7221/7221 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | tt_setup_repair | 3.5 | repair_TNS best 568.198 last 568.198 rows 12 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8419/8419 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-1639086 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/84 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 24044.1 last 24044.1 rows 488 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3657632 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 32781.4 last 32781.4 rows 10 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | abstract_exact | 15.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 13.8 | drt_violations best 1 last 1 rows 50 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 2.1 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 2.1 | last meaningful line 0.3 h ago (306/1312 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (6473/6473 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1532579 | kv3_pve | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6328/6328 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1687407 | sle_hc0 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | generate_abstract | 13.5 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1556354 | slice_station__t50 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | eco2-base-3351420 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-3540114 | eco2-base | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6356/6356 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (1766/1766 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 19.1 | last meaningful line 0.2 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | postcts_gate_TT | 21.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 7128 last 7128 rows 125 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 12938.6 last 12938.6 rows 366 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.2 h ago (72/76 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.3 h ago (72/79 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 24855.9 last 24855.9 rows 419 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3668525 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 77950.2 last 77950.2 rows 301 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3721980 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3649505 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 24096.9 last 24096.9 rows 582 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (2318/3481 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 35911.4 last 35911.4 rows 299 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3412213 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | tt_setup_repair | 2.0 | repair_Violations best 155177 last 155177 rows 3 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 6.1 | last meaningful line 1.5 h ago (318/1326 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | 5_2_route | 5.1 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | pregrt_ff_hold | 2.4 | repair_TNS best 25355.5 last 25355.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3235509 | kv3_pv_v12e | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8176 last 0.8176 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | tt_setup_repair | 2.2 | repair_TNS best 2044.55 last 2044.55 rows 159 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v8-3086955 | kv3_pv_v8 | 3_3_place_gp | 0.6 | overflow best 0.132 last 0.132 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-3827337 | ot_s81sl_leaf__t32 | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (292/1301 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | pregrt_ff_hold | 4.6 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | postcts_gate_TT | 8.4 | last meaningful line 0.0 h ago (724/724 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3890036 | sle_st_b_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (3595/3595 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (6183/6183 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | tt_setup_repair | 7.6 | repair_TNS best 61034.8 last 61034.8 rows 2369 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-4150834 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-base-3642373 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.7 | last meaningful line 2.5 h ago (70/125 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1639123 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.7 | last meaningful line 1.8 h ago (70/101 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 21.4 | last meaningful line 0.7 h ago (1291/2306 lines) | YOUNG: evidence 1.2 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-1498554 | col_h9_r1__t1 | 3_2_place_iop | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-751820 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4110484 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1277891 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 255 last 255 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-897893 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3622536 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 33537.7 last 33537.7 rows 163 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1818840 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | selrange | 1.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 6.0 | repair_Viol best 46 last 46 rows 4 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3456327 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 1.6 | last meaningful line 1.0 h ago (318/1325 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1085335 | kv3_hg_v1p3__r8c662a835 | tt_setup_repair | 0.3 | repair_Viol best 5728 last 5728 rows 64 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | tt_setup_repair | 4.9 | repair_TNS best 2542.06 last 2542.06 rows 491 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | tt_setup_repair | 1.7 | repair_Remaining best 289574 last 289574 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 7.7 | last meaningful line 0.5 h ago (279/1285 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | tt_setup_repair | 3.9 | repair_TNS best 4260.4 last 4260.4 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3602341 | kv3_pv_v6n | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (7924/7924 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3203131 | kv3_pv_v6ne | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (8216/8216 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | pregrt_ff_hold | 4.9 | repair_Violations best 1364 last 1370 rows 51 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | pregrt_ff_hold | 1.8 | repair_TNS best 544005 last 544005 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3255297 | ot_s81sl_leaf__t45 | hold_gate | 1.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2877905 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 2.0 | repair_TNS best 105127 last 105127 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 4.9 | repair_TNS best 1.07636e+06 last 1.07636e+06 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | pregrt_ff_hold | 1.9 | last meaningful line -0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 9.9 | last meaningful line 0.3 h ago (302/303 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | hat_gate_after_TT | 3.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | pregrt_ff_hold | 1.6 | repair_TNS best 338680 last 338680 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7987/7987 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 0.8 h ago (72/81 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 1.8 h ago (70/115 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 5.5 | last meaningful line 4.3 h ago (71/124 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.4 | last meaningful line 3.3 h ago (70/103 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 66587.6 last 66587.6 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 120931 last 120931 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | tt_setup_repair | 4.7 | repair_TNS best 10448.9 last 10448.9 rows 177 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | hold_gate | 4.6 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-245641 | col_h9_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 14 last 16 rows 5 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 74438.5 last 74438.5 rows 314 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 13.4 | drt_violations best 19060 last 19060 rows 2 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3692691 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | tt_setup_repair | 2.5 | repair_TNS best 19527.5 last 19527.5 rows 85 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.8 | last meaningful line 1.0 h ago (48/48 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 3_5_place_dp | 5.4 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (9374/9374 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.8 | repair_TNS best 694467 last 694467 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | tt_setup_repair | 0.9 | repair_Viol best 1 last 1 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | postcts_gate_TT | 13.4 | last meaningful line -0.0 h ago (54238/54238 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | postcts_gate_FF | 4.7 | last meaningful line 0.0 h ago (945/945 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 3.0 | last meaningful line 3.0 h ago (3/3 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel1 | so_249889_ff_88159 | so_249889_ff_88159 | signoff | 0.7 |  | NO-DATA: empty log |  |
| intel1 | so_249889_tt_88159 | so_249889_tt_88159 | signoff | 0.7 |  | NO-DATA: empty log |  |
| intel1 | so_807690_ff_30440 | so_807690_ff_30440 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel1 | so_807690_tt_30440 | so_807690_tt_30440 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_1_grt | 5.2 | last meaningful line 1.0 h ago (302/1312 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6361/6361 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 5.2 | last meaningful line 0.3 h ago (279/1283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 15.4 | last meaningful line 3.7 h ago (281/1326 lines) | YOUNG: evidence 4.0 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 15.4 | last meaningful line 0.8 h ago (283/1299 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 15.4 | last meaningful line 0.2 h ago (284/1289 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 15.4 | last meaningful line 0.0 h ago (287/289 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| intel2 | eco2-base-2210391 | eco2-base | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 13.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 18.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 19.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 8.4 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 11.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 13.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 10.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 28.4 | repair_TNS best 55608.9 last 55608.9 rows 13 | before-window best 60689, window best 55608.9 | PROGRESS: repair_TNS improved 8.4 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | pregrt_ff_hold | 1.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-1476462 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.1 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t16-676196 | serdes__t16 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 19.8 | drt_violations best 3386 last 3386 rows 13 | before-window best 32512, window best 3386 | PROGRESS: drt_violations improved 89.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 19.9 | drt_violations best 148 last 1403 rows 18 | before-window best 33057, window best 148 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 22.4 | drt_violations best 7660 last 7660 rows 13 | before-window best 20434, window best 7660 | PROGRESS: drt_violations improved 62.5 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 16.2 | drt_violations best 2887 last 13682 rows 18 | before-window best 7215, window best 2887 | PROGRESS: drt_violations improved 60.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 16.5 | drt_violations best 2572 last 2572 rows 10 | before-window best 111560, window best 2572 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 16.5 | drt_violations best 1279 last 1279 rows 12 | before-window best 111560, window best 1279 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 1 last 1 rows 47 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 21.5 | drt_violations best 4580 last 4580 rows 12 | before-window best 54262, window best 4580 | PROGRESS: drt_violations improved 91.6 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_1_grt | 5.5 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | tt_setup_repair | 3.6 | repair_TNS best 0 last 0 rows 965 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-20154 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1088389 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | 5_1_grt | 4.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 13.8 | drt_violations best 11852 last 11852 rows 3 | before-window best 98676, window best 11852 | PROGRESS: drt_violations improved 88.0 % in window |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | tt_setup_repair | 9.5 | repair_TNS best 0 last 0 rows 633 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 13.1 | drt_violations best 27 last 27 rows 20 | before-window best 112687, window best 27 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 13.4 | drt_violations best 23 last 23 rows 18 | before-window best 134995, window best 23 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 21.8 | drt_violations best 6 last 6 rows 30 | before-window best 48886, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |

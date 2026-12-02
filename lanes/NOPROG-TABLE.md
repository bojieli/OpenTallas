# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'UNSIGNABLE': 2, 'GRT-LABEL': 21, 'NO-DATA': 14, 'YOUNG': 221, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 27.2 | repair_TNS best 59765.6 last 59765.6 rows 3 | before-window best 60689, window best 59765.6 | NO-PROGRESS: repair_TNS best 59765.6 vs 60689 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-CONG decid |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 17.6 | last meaningful line 13.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 28.8 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | pregrt_ff_hold | 10.3 | repair_TNS best 171128 last 171128 rows 1 | before-window best 171128, window best 171128 | NO-PROGRESS: repair_TNS best 171128 vs 171128 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 10.6 | last meaningful line 10.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | pregrt_ff_hold | 7.1 | repair_TNS best 276930 last 276930 rows 1 | before-window best 276930, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 33848 last 33848 rows 1 | before-window best 33848, window best 33848 | NO-PROGRESS: repair_TNS best 33848 vs 33848 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | tt_setup_repair_grt | 21.0 | repair_Violations best 1762 last 1762 rows 64 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -407.99 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | tt_setup_repair_grt | 21.1 | last meaningful line 0.0 h ago (57/57 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -485.10 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 29.0 | drt_violations best 16 last 16 rows 55 | before-window best 16, window best 16 | NO-PROGRESS: drt_violations best 16 vs 16 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 10.7 | last meaningful line 10.3 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 29.0 | last meaningful line 19.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 19.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-2111720 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 14.2 | last meaningful line 9.5 h ago (285/1322 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 14.2 | last meaningful line 11.5 h ago (281/1334 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 14.1 | last meaningful line 10.5 h ago (282/1319 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.2 | last meaningful line 14.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 17.1 | last meaningful line 14.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 5_1_grt | 11.7 | grt rounds 5 overflow 5:110203 -> 10:2081 -> 15:1729 -> 20:1760 -> 25:2178 | GRT-LABEL: DESIGN-FAIL: overflow 2081 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 3.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 29.2 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_1_grt | 3.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 10.1 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 5.9 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 12.4 | grt rounds 2 overflow 5:74452 -> 10:56478 | GRT-LABEL: DESIGN-FAIL: overflow 56478 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 20.6 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 24.0 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 10.4 | grt rounds 4 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 11.7 | grt rounds 4 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 11.2 | grt rounds 2 overflow 5:14034 -> 10:4928 | GRT-LABEL: DESIGN-FAIL: overflow 4928 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 20.9 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:17332 -> 10:16340 | GRT-LABEL: DESIGN-FAIL: overflow 16340 at round 10 > 1000 |  |
| epyc8 | dpkit-serdes__t15__cla2127225-1089690 | serdes__t15 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:39108 -> 10:8635 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3456327 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 0.4 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-1421868 | ot_s81sl_leaf__t10 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:14381 -> 10:7709 | GRT-LABEL: DESIGN-FAIL: overflow 7709 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 8.5 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:81095 -> 10:23971 | GRT-LABEL: DESIGN-FAIL: overflow 23971 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-svc-lo-dsdv-svc-rs--t4-dump-3951274 | svc-lo-dsdv-svc-rs--t4-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbf_q00_s2-2405646 | cbf_q00_s2 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-3973672 | col_h10_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3670147 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 6_report | 12.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-7056 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 3745.04 last 3745.04 rows 123 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 81995 last 81995 rows 286 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 31330.8 last 31330.8 rows 47 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1650463 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | tt_setup_repair | 2.2 | repair_TNS best 3513.92 last 3513.92 rows 202 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5801/5801 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 9.6 | drt_violations best 332300 last 332300 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | pregrt_ff_hold | 8.7 | repair_TNS best 125213 last 125213 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 11.8 | repair_Violations best 133 last 133 rows 151 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-342926 | serdes__t3 | tt_setup_repair | 2.5 | repair_Remaining best 259946 last 259946 rows 218 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | tt_setup_repair_grt | 2.2 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_3_fillcell | 11.9 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 6_report | 12.3 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1732734 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.2 | last meaningful line 1.8 h ago (50/50 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | eco2-base-552996 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3338368-16326 | 3338368 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3185502_ff_49123 | so_3185502_ff_49123 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | so_3185502_tt_49123 | so_3185502_tt_49123 | signoff | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2828279 | cbf_q00 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5130/5130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7233/7233 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-4030330 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2655 last 0.2655 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7686/7686 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (72/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3824873 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4049157 | col_h9_r0_p4__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1224632 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 54239.4 last 54239.4 rows 220 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-85324 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4284 last 0.4284 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-180480 | col_h9_r1__t1 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-582343 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 50828.6 last 50828.6 rows 666 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1231460 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 55833.9 last 55833.9 rows 215 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (401/401 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 5492.67 last 5492.67 rows 215 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | postcts_gate_FF | 13.5 | last meaningful line 0.0 h ago (2027/2027 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.3 | last meaningful line 3.0 h ago (47/47 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2867824 | kv3_hgi_v8 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (13273/13273 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 4.7 | repair_TNS best 88185.4 last 88185.4 rows 762 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | postplace_setup | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.2 | last meaningful line 0.0 h ago (1087/1087 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7364/7364 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7430/7430 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 4.8 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-4029819 | ot_s81sl_leaf__t34 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-3074442 | ot_s81sl_leaf__t52 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 4_1_cts | 0.9 | repair_Viol best 1162 last 1162 rows 1197 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | pregrt_ff_hold | 2.2 | repair_TNS best 671401 last 671401 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-2425871 | ot_s81sl_leaf__t70 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (280/1284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3086742 | ot_s81sl_leaf__t70 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7527/7527 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5548/5548 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.7 | overflow best 0.2983 last 0.4593 rows 768 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-902345 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.0 | last meaningful line 0.5 h ago (80/80 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (2582/2588 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | postcts_gate_TT | 3.7 | last meaningful line 0.0 h ago (897/897 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | pregrt_ff_hold | 4.1 | repair_TNS best 132936 last 132936 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 2.5 h ago (70/108 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 2.5 h ago (70/123 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.7 | last meaningful line 2.5 h ago (70/108 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (3534/3534 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | postcts_gate_TT | 5.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | postcts_gate_FF | 5.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 6_report | 17.5 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 5.9 | last meaningful line 1.5 h ago (318/1327 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 9.7 | last meaningful line 1.2 h ago (308/1318 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (11337/11337 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_1_grt | 7.0 | repair_TNS best 18.635 last 18.635 rows 8 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_2_route | 13.9 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 11.9 | drt_violations best 4764 last 4764 rows 6 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7437/7437 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (723/723 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (510/510 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3657632 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 33782.7 last 33782.7 rows 146 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 87505.2 last 87505.2 rows 123 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | tt_setup_repair | 2.6 | repair_Violations best 7040 last 7040 rows 7 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 1 last 1 rows 33 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | abstract_exact | 15.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-544555 | col_h9_r2__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-262214 | kv3_hg | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7018/7019 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6289/6289 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | pregrt_ff_hold | 9.9 | repair_TNS best 61035.7 last 61035.7 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | eco2-base-3351420 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-3540114 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_419360_ff_22666 | so_419360_ff_22666 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_419360_tt_22666 | so_419360_tt_22666 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 17.8 | last meaningful line 0.0 h ago (1274/1274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 20.3 | last meaningful line 2.8 h ago (1285/2335 lines) | YOUNG: evidence 3.1 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1080/1080 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1528/1528 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 6_report | 24.9 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3668525 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 14948.7 last 14948.7 rows 46 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2827667 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3721980 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 43705.4 last 43705.4 rows 639 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3649505 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 13421.1 last 13421.1 rows 45 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.1 h ago (1280/2287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 16 last 16 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3412213 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 169826 last 169826 rows 73 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7822/7822 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.8 | last meaningful line 0.3 h ago (318/320 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6099/6099 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (7517/7517 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-3827337 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 2.4 | repair_TNS best 786003 last 786003 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-635805 | sle_ctl | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-605083 | sle_hc0 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 4_1_cts | 3.4 | last meaningful line 0.3 h ago (7350/7350 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (5938/5938 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | tt_setup_repair | 6.3 | repair_TNS best 1.35567e+06 last 1.35567e+06 rows 159 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cldc737267-2780454 | slw_hc2 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | pregrt_ff_hold | 3.3 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (9025/9025 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | eco2-base-41846 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 1.3 h ago (70/96 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1639123 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.5 h ago (70/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | hat_gate_before_FF | 20.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3773695 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.4103 last 0.4103 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4110484 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 50828.6 last 50828.6 rows 689 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-897893 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 1300.19 last 1300.19 rows 324 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-20154 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1818840 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 70841.5 last 70841.5 rows 262 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | selrange | 2.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3997137 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3941881 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 4.8 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3581892 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 5.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 4.8 | last meaningful line 0.2 h ago (272/1279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 17.5 | last meaningful line 2.8 h ago (323/1333 lines) | YOUNG: evidence 3.5 h < 6 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | tt_setup_repair | 0.1 | repair_Violations best 8 last 27 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v3-405097 | kv3_pc_v3 | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (11240/11240 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7534/7534 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | pregrt_ff_hold | 6.4 | repair_TNS best 94861.6 last 94861.6 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (7405/7405 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3602341 | kv3_pv_v6n | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3203131 | kv3_pv_v6ne | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | pregrt_ff_hold | 6.3 | repair_TNS best 124347 last 124347 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 1.06409e+06 last 1.06409e+06 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3255297 | ot_s81sl_leaf__t45 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2877905 | ot_s81sl_leaf__t6 | 4_1_cts | 0.7 | repair_Viol best 1296 last 1296 rows 367 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | pregrt_ff_hold | 3.6 | repair_TNS best 1.01964e+06 last 1.01964e+06 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 3.7 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4467/4467 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 8.6 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | abstract_exact | 8.9 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (1308/2008 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_25 | tiles_head_r21_native_tiles_t25_25 | drt | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t4_25 | tiles_head_r21_native_tiles_t4_25 | drt | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5484/5485 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (282/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 6_report | 11.7 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (4045/4045 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.5 h ago (70/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.2 | last meaningful line 3.0 h ago (71/124 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 2.0 h ago (70/103 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 12.5 | drt_violations best 98676 last 98676 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | tt_setup_repair | 3.6 | repair_TNS best 42485.1 last 42485.1 rows 85 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | tt_setup_repair | 3.1 | repair_TNS best 31418.8 last 31418.8 rows 317 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 56935.3 last 56935.3 rows 516 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 25143.7 last 25143.7 rows 409 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 52462.2 last 52462.2 rows 559 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 13996.6 last 13996.6 rows 48 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.5 h ago (71/96 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 12.2 | drt_violations best 95085 last 95085 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 19017.4 last 19017.4 rows 288 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3692691 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 34375.6 last 34375.6 rows 314 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 133045 last 133045 rows 116 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 5.6 | last meaningful line 0.1 h ago (458/458 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3521685 | kv3_pc_v1 | 3_5_place_dp | 5.2 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12-1305671 | kv3_pv_v12 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (7521/7521 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 3_5_place_dp | 4.1 | repair_Remaining best 724751 last 724751 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | tt_setup_repair | 8.3 | repair_TNS best 1599.08 last 1599.08 rows 296 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (106/106 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7920/7920 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-1975346 | serdes__t12 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (290/1297 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | abstract_exact | 12.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | postcts_gate_TT | 12.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (279/1286 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 1.8 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | otc-3746590-15879 | 3746590 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | so_3405416_ff_60665 | so_3405416_ff_60665 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel1 | so_3405416_tt_60665 | so_3405416_tt_60665 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | hat_gate_before_TT | 3.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | pregrt_ff_hold | 3.9 | repair_TNS best 30152 last 30152 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | tt_setup_repair | 3.9 | repair_TNS best 195.721 last 195.721 rows 913 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 14.2 | last meaningful line 2.5 h ago (281/1318 lines) | YOUNG: evidence 2.8 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 14.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | tt_setup_repair_grt | 14.1 | repair_Remaining best 185313 last 185313 rows 310 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | tt_setup_repair_grt | 14.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco-abs-3915542 | eco-abs | generate_abstract | 0.1 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco2-base-2210391 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1225106-13596 | 1225106 | signoff | 2.0 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 17.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 18.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 6.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 10.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 12.8 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 9.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | tt_setup_repair | 0.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3337866 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3471036 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 17.0 | drt_violations best 3 last 3 rows 52 | before-window best 17, window best 3 | PROGRESS: drt_violations improved 82.4 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 1 last 1 rows 51 | before-window best 14123, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 17.6 | last meaningful line 0.0 h ago (112/112 lines) | PROGRESS: log still growing |  |
| epyc13 | ap-ageom-kw-col-h9-r2--t1--clce45cab5--pv06a1adf6-dump-511446 | col-h9-r2--t1--clce45cab5--pv06a1adf6-dump | 3_5_place_dp | 0.0 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 18.3 | drt_violations best 5978 last 5978 rows 11 | before-window best 164869, window best 5978 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 18.4 | drt_violations best 1730 last 1730 rows 13 | before-window best 170569, window best 1730 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 20.9 | drt_violations best 9232 last 9232 rows 12 | before-window best 25930, window best 9232 | PROGRESS: drt_violations improved 64.4 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 15.2 | drt_violations best 2887 last 13682 rows 18 | before-window best 19127, window best 2887 | PROGRESS: drt_violations improved 84.9 % in window |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 77 last 77 rows 11 | before-window best 99536, window best 77 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 6251 last 6251 rows 4 | before-window best 111560, window best 6251 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 15.5 | drt_violations best 3771 last 3771 rows 7 | before-window best 111560, window best 3771 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 19 last 19 rows 13 | before-window best 101163, window best 19 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 14.9 | drt_violations best 2 last 2 rows 54 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 12.5 | drt_violations best 17501 last 17501 rows 1 | before-window best 17501, window best 17501 | PROGRESS: drt_violations: active iteration at 3989 < best completed total 17501 (in-iterat |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | pregrt_ff_hold | 8.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 20.3 | drt_violations best 8542 last 8542 rows 10 | before-window best 179943, window best 8542 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 20.7 | last meaningful line 0.2 h ago (162/162 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3622536 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_m-781339 | col_m | 5_1_grt | 2.0 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 11.9 | drt_violations best 51 last 51 rows 14 | before-window best 112687, window best 51 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 12.2 | drt_violations best 1574 last 1574 rows 6 | before-window best 134995, window best 1574 | PROGRESS: drt_violations improved 98.8 % in window |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 4.8 | grt_overflow best 0 last 40 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 20.5 | drt_violations best 27 last 30 rows 20 | before-window best 69438, window best 27 | PROGRESS: drt_violations improved 100.0 % in window |  |

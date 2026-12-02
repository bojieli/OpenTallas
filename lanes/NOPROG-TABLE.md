# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'GRT-LABEL': 20, 'YOUNG': 221, 'NO-DATA': 17, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 30}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 17.9 | last meaningful line 14.0 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 29.3 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 11.1 | last meaningful line 10.5 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2827667 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | pregrt_ff_hold | 6.8 | repair_TNS best 124347 last 124347 rows 1 | before-window best 124347, window best 124347 | NO-PROGRESS: repair_TNS best 124347 vs 124347 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (AUTOCLOSE decides; neve |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 11.2 | last meaningful line 10.8 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 29.5 | last meaningful line 20.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-2111720 | col_h9_r2__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 2214.38 last 2214.38 rows 1 | before-window best 2214.38, window best 2214.38 | NO-PROGRESS: repair_TNS best 2214.38 vs 2214.38 before window: < 2 % in 2 h | CANCELLED |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 14.7 | last meaningful line 10.0 h ago (285/1323 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 14.7 | last meaningful line 12.0 h ago (281/1335 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 14.6 | last meaningful line 11.0 h ago (282/1320 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.7 | last meaningful line 15.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 17.6 | last meaningful line 14.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 3.4 | grt rounds 1 overflow 5:47073 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 30.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:25780 -> 10:24469 | GRT-LABEL: DESIGN-FAIL: overflow 24469 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 10.8 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 6.7 | grt rounds 2 overflow 5:56283 -> 10:40830 | GRT-LABEL: DESIGN-FAIL: overflow 40830 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 21.3 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 24.7 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 11.2 | grt rounds 4 overflow 5:105269 -> 10:3677 -> 15:2547 -> 20:2390 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 12.4 | grt rounds 4 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 11.9 | grt rounds 2 overflow 5:19491 -> 10:10498 | GRT-LABEL: DESIGN-FAIL: overflow 10498 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 21.7 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:17494 -> 10:16537 | GRT-LABEL: DESIGN-FAIL: overflow 16537 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-3456327 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 18.0 | grt rounds 2 overflow 5:34348 -> 10:33478 | GRT-LABEL: DESIGN-FAIL: overflow 33478 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 9.0 | grt rounds 5 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 -> 25:2227 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:32364 -> 10:1800 | GRT-LABEL: DESIGN-FAIL: overflow 1800 at round 10 > 1000 |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 13.2 | grt rounds 2 overflow 5:81095 -> 10:23971 | GRT-LABEL: DESIGN-FAIL: overflow 23971 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_1_grt | 4.4 | grt rounds 2 overflow 5:21685 -> 10:15888 | GRT-LABEL: DESIGN-FAIL: overflow 15888 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-3973672 | col_h10_r2__t1 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3670147 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1994 last 0.1994 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | generate_abstract | 12.6 | last meaningful line 0.1 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3337866 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 55058.2 last 55058.2 rows 497 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 7149.63 last 7149.63 rows 12 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1650463 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3471036 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line -0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 232447 last 232447 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_LP__t2-3541444 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7020/7020 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 9.9 | drt_violations best 332300 last 332300 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | pregrt_ff_hold | 8.9 | repair_TNS best 125213 last 125213 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-3760908 | kv3_pv_v3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (9610/9610 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 12.0 | repair_Violations best 133 last 133 rows 151 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (265/1271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 6_report | 12.1 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | generate_abstract | 12.5 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1732734 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.5 | last meaningful line 2.0 h ago (50/50 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | eco2-base-552996 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-38406-19019 | 38406 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-66995-8731 | 66995 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | so_3185502_ff_49123 | so_3185502_ff_49123 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | so_3185502_tt_49123 | so_3185502_tt_49123 | signoff | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00__cl870de686-308578 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6032/6032 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-740065 | col_h10_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (730/730 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | tt_setup_repair | 2.0 | repair_TNS best 14.896 last 14.896 rows 99 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-651320 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-273532 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6689/6690 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.8 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 0.5 h ago (72/84 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-823101 | col_h9_r0_p3__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (565/565 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4049157 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 171204 last 171204 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 99016.5 last 99016.5 rows 108 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1224632 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 24096.9 last 24096.9 rows 558 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-949447 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 42 last 42 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 82267.3 last 82267.3 rows 151 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-582343 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 12033 last 12033 rows 131 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1231460 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 24096.9 last 24096.9 rows 555 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1186054 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | postcts_gate_FF | 14.0 | last meaningful line 0.3 h ago (2679/2679 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.8 | last meaningful line 3.5 h ago (47/47 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (13716/13716 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 5.2 | repair_TNS best 26633 last 26633 rows 971 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-923466 | kv3_pv_v4ne | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (7635/7635 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.7 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | 5_2_route | 5.3 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-3074442 | ot_s81sl_leaf__t52 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8347/8347 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8415/8415 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-2425871 | ot_s81sl_leaf__t70 | 5_1_grt | 4.0 | last meaningful line 0.7 h ago (280/1290 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3086742 | ot_s81sl_leaf__t70 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (8956/8956 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7636/7636 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (6626/6626 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-4135639 | slw_su_l1 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 3.2 | overflow best 0.2983 last 0.471 rows 937 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-902345 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (80/80 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | postcts_gate_TT | 5.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t12_2 | tiles_head_r21_native_tiles_t12_2 | drt | 0.2 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t13_24 | tiles_head_r21_native_tiles_t13_24 | drt | 0.1 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | 5_2_route | 4.4 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 5_2_route | 4.4 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | tt_setup_repair | 4.0 | repair_Remaining best 140953 last 140953 rows 47 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 58055 last 58055 rows 93 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (3403/3476 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (1282/1283 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | abstract_exact | 18.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 6.7 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | tt_setup_repair | 4.5 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_1_grt | 7.7 | last meaningful line 0.2 h ago (2003/2017 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_2_route | 14.7 | drt_violations best 84494 last 84494 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_3_fillcell | 12.7 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-664530 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6727/6727 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | tt_setup_repair | 3.0 | repair_TNS best 38150.3 last 38150.3 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-250199 | col_h9_r0_p5__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8000/8001 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-430488 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 5125.41 last 5125.41 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-184865 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 119260 last 119260 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3657632 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 17041.8 last 17041.8 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 89636.3 last 89636.3 rows 129 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 6_1_fill | 14.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 13.3 | drt_violations best 1 last 1 rows 45 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-262214 | kv3_hg | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7108/7108 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6330/6330 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | pregrt_ff_hold | 10.4 | repair_TNS best 61035.7 last 61035.7 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5947/5947 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | eco2-base-3351420 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-3540114 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-738156-29442 | 738156 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-775067-13269 | 775067 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_1081134_ff_53433 | so_1081134_ff_53433 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_1081134_tt_53433 | so_1081134_tt_53433 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2901574 | col_h10_r0_p1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 5_1_grt | 9.1 | last meaningful line 0.2 h ago (1281/2286 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_2_route | 18.6 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 21.0 | last meaningful line 0.7 h ago (2363/3568 lines) | YOUNG: evidence 3.9 h < 6 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2319792 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7538/7538 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7754/7754 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 103388 last 103388 rows 98 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3668525 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3721980 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3649505 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 61521 last 61521 rows 198 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | tt_setup_measure_grt | 5.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 6287.29 last 6287.29 rows 461 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3412213 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 50853.1 last 50853.1 rows 4 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (1168/1168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (8046/8046 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.6 | last meaningful line 1.0 h ago (318/1325 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | postcts_gate_TT | 4.6 | last meaningful line 0.0 h ago (610/610 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | tt_setup_repair | 1.9 | repair_Violations best 77016 last 77016 rows 2 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3235509 | kv3_pv_v12e | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (8294/8294 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8-3086955 | kv3_pv_v8 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-3827337 | ot_s81sl_leaf__t32 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (292/293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (7586/7586 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | hat_gate_after_TT | 7.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (6008/6008 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | tt_setup_repair | 7.1 | repair_TNS best 428045 last 428045 rows 1031 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (1015/1032 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | tt_setup_repair | 3.1 | repair_Remaining best 296650 last 296650 rows 141 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | eco2-fin-2357044 | eco2-fin | 6_report | 0.4 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3086185_ff_99105 | so_3086185_ff_99105 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_3086185_tt_99105 | so_3086185_tt_99105 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 1.8 h ago (70/110 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1639123 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 1.0 h ago (70/101 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 20.6 | last meaningful line 0.0 h ago (1211/1211 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | tt_setup_repair | 2.5 | repair_TNS best 56473.2 last 56473.2 rows 120 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4110484 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 8095.16 last 8095.16 rows 198 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-897893 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-3622536 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-20154 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1818840 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 44014.7 last 44014.7 rows 688 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_m-781339 | col_m | 5_1_grt | 2.5 | repair_Viol best 75 last 75 rows 11 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | 4_1_cts | 2.7 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3997137 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 5.3 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-457189 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-4172067 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 5.3 | repair_Remaining best 40658 last 40658 rows 265 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3852601 | kv3_hgi_v2 | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (301/1308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-405097 | kv3_pc_v3 | 3_5_place_dp | 2.8 | last meaningful line 0.2 h ago (125/125 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | tt_setup_repair | 4.1 | repair_TNS best 7373.8 last 7373.8 rows 104 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7987/7987 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (7756/7756 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6n-3602341 | kv3_pv_v6n | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3203131 | kv3_pv_v6ne | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (7632/7632 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 1.06409e+06 last 1.06409e+06 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7274/7274 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3255297 | ot_s81sl_leaf__t45 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7461/7461 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2877905 | ot_s81sl_leaf__t6 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (10552/10552 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | pregrt_ff_hold | 4.1 | repair_TNS best 1.01964e+06 last 1.01964e+06 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | pregrt_ff_hold | 4.2 | repair_TNS best 1.07636e+06 last 1.07636e+06 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5087/5087 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 9.1 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_38108_tt_21614 | so_38108_tt_21614 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | tiles_head_r21_native_tiles_t13_10 | tiles_head_r21_native_tiles_t13_10 | drt | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t17_27 | tiles_head_r21_native_tiles_t17_27 | drt | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-2393461 | cbf_q01 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5684/5684 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-3507221 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (7524/7524 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | generate_abstract | 12.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.0 h ago (72/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 1.0 h ago (70/92 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.7 | last meaningful line 3.5 h ago (71/124 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.6 | last meaningful line 2.5 h ago (70/103 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 35388.9 last 35388.9 rows 55 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 13.0 | drt_violations best 19240 last 19240 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | tt_setup_repair | 4.1 | repair_TNS best 8826.81 last 8826.81 rows 277 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 24096.9 last 24096.9 rows 558 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 53714.4 last 53714.4 rows 736 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 21794.2 last 21794.2 rows 7 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | tt_setup_repair | 3.9 | repair_TNS best 50828.6 last 50828.6 rows 775 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 181056 last 181056 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 12.7 | drt_violations best 95085 last 95085 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | hold_gate | 2.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3692691 | col_h9_r2__t1 | tt_setup_repair | 2.2 | repair_TNS best 9516.59 last 9516.59 rows 107 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 53157.6 last 53157.6 rows 359 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.1 | last meaningful line 0.3 h ago (48/48 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 3_5_place_dp | 4.6 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | tt_setup_repair | 8.8 | repair_TNS best 382.596 last 382.596 rows 433 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3n-2407589 | kv3_pv_v3n | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | pregrt_ff_hold | 2.1 | repair_TNS best 77274.5 last 77274.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5760/5760 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | abstract_exact | 13.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | postcts_gate_TT | 12.7 | last meaningful line 0.0 h ago (944/944 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | hat_gate_after_TT | 3.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 2.3 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | otc-4108898-27892 | 4108898 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | postcts_gate_TT | 5.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | pregrt_ff_hold | 4.4 | repair_TNS best 3307.25 last 3307.25 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 14.7 | last meaningful line 3.0 h ago (281/1321 lines) | YOUNG: evidence 3.3 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 14.7 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | hat_gate_before_TT | 14.6 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | hat_gate_before_TT | 14.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco2-base-2210391 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 18.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 19.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 7.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 11.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 9.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 27.4 | repair_TNS best 58928 last 58928 rows 5 | before-window best 60689, window best 58928 | PROGRESS: repair_TNS improved 2.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-7056 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 17.2 | drt_violations best 3 last 3 rows 52 | before-window best 17, window best 3 | PROGRESS: drt_violations improved 82.4 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 15.8 | drt_violations best 1 last 1 rows 51 | before-window best 1823, window best 1 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-serdes__t3-342926 | serdes__t3 | tt_setup_repair | 2.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 17.8 | last meaningful line 0.1 h ago (151/151 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-807881 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-368433 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-serdes__t16-676196 | serdes__t16 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 19.0 | drt_violations best 4156 last 4156 rows 12 | before-window best 47899, window best 4156 | PROGRESS: drt_violations improved 91.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 19.2 | drt_violations best 220 last 220 rows 16 | before-window best 47756, window best 220 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 21.7 | drt_violations best 7660 last 7660 rows 13 | before-window best 23091, window best 7660 | PROGRESS: drt_violations improved 66.8 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 15.7 | drt_violations best 2887 last 13682 rows 18 | before-window best 7748, window best 2887 | PROGRESS: drt_violations improved 62.7 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-749135 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-779178 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 3441 last 3441 rows 8 | before-window best 111560, window best 3441 | PROGRESS: drt_violations improved 96.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 2572 last 2572 rows 10 | before-window best 111560, window best 2572 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-878835 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 1 last 1 rows 39 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 15.4 | drt_violations best 2 last 2 rows 54 | before-window best 3, window best 2 | PROGRESS: drt_violations improved 33.3 % in window |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 13.0 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1676880 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 21.0 | drt_violations best 6330 last 6330 rows 11 | before-window best 179943, window best 6330 | PROGRESS: drt_violations improved 96.5 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2067924 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | tt_setup_repair_grt | 2.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | tt_setup_repair | 4.0 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 12.4 | drt_violations best 47 last 47 rows 15 | before-window best 112687, window best 47 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 12.7 | drt_violations best 526 last 526 rows 10 | before-window best 134995, window best 526 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 21.0 | drt_violations best 10 last 10 rows 23 | before-window best 69438, window best 10 | PROGRESS: drt_violations improved 100.0 % in window |  |

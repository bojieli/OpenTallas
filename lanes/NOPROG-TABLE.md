# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 19, 'UNSIGNABLE': 1, 'GRT-LABEL': 21, 'YOUNG': 208, 'NO-DATA': 11, 'KEEP': 6, 'EXCLUDED': 3, 'PROGRESS': 43}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 16.6 | last meaningful line 12.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 16.7 | last meaningful line 13.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 16.6 | last meaningful line 13.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 27.8 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 158106 last 158106 rows 1 | before-window best 158106, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 133513 last 133513 rows 1 | before-window best 133513, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-714469 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 233196 last 233196 rows 1 | before-window best 233196, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 9.4 | last meaningful line 8.8 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 2367.8 last 2367.8 rows 1 | before-window best 2367.8, window best 2367.8 | NO-PROGRESS: repair_TNS best 2367.8 vs 2367.8 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (S81-COL-R2 decides; nev |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | pregrt_ff_hold | 5.7 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-935804 | col_h9_r2__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 20.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -396.32 ps (< -300, gate TT >= -42); job age 20 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 20.0 | last meaningful line 16.5 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 9.7 | last meaningful line 9.3 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 28.0 | last meaningful line 18.9 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 18.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 13.2 | last meaningful line 10.5 h ago (281/1332 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 13.2 | repair_TNS best 731.782 last 731.782 rows 1 | before-window best 731.782, window best 731.782 | NO-PROGRESS: repair_TNS best 731.782 vs 731.782 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.2 | last meaningful line 13.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 16.1 | last meaningful line 13.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 5_1_grt | 10.7 | grt rounds 5 overflow 5:110203 -> 10:2081 -> 15:1729 -> 20:1760 -> 25:2178 | GRT-LABEL: DESIGN-FAIL: overflow 2081 at round 10 > 1000 |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:9229 -> 10:1837 | GRT-LABEL: DESIGN-FAIL: overflow 1837 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 28.2 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:50163 -> 10:24095 | GRT-LABEL: DESIGN-FAIL: overflow 24095 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 11.4 | grt rounds 2 overflow 5:74452 -> 10:56478 | GRT-LABEL: DESIGN-FAIL: overflow 56478 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 19.6 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 23.2 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 9.7 | grt rounds 3 overflow 5:105269 -> 10:3677 -> 15:2547 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | 5_1_grt | 10.9 | grt rounds 5 overflow 5:109798 -> 10:2184 -> 15:1850 -> 20:1864 -> 25:2228 | GRT-LABEL: DESIGN-FAIL: overflow 2184 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 10.9 | grt rounds 4 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 20.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 20.2 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:20913 -> 10:15352 | GRT-LABEL: DESIGN-FAIL: overflow 15352 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-342813 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:51379 -> 10:36243 | GRT-LABEL: DESIGN-FAIL: overflow 36243 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 7.5 | grt rounds 4 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_1_grt | 2.9 | grt rounds 2 overflow 5:21685 -> 10:15888 | GRT-LABEL: DESIGN-FAIL: overflow 15888 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 13.2 | grt rounds 6 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 -> 25:2341 -> 30:544 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 13.1 | grt rounds 6 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 -> 25:3282 -> 30:736 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-2405646 | cbf_q00_s2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_2_route | 11.4 | drt_violations best 15067 last 15067 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-7056 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 100451 last 100451 rows 109 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 46235.8 last 46235.8 rows 219 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 14109.1 last 14109.1 rows 182 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 96137.9 last 96137.9 rows 241 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 8102.69 last 8102.69 rows 203 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1650463 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 133308 last 133308 rows 173 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2390576 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 8.6 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1197906 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | pregrt_ff_hold | 7.7 | repair_TNS best 125213 last 125213 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 10.8 | repair_Violations best 133 last 133 rows 151 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6289/6289 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | abstract_exact | 11.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_2_route | 10.9 | drt_violations best 27840 last 27840 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_2_route | 11.3 | drt_violations best 20482 last 20482 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1732734 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | eco2-base-552996 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1386389-7018 | 1386389 | signoff | 0.8 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-2344269-26349 | 2344269 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2828279 | cbf_q00 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-1037755 | cbf_q00 | 3_3_place_gp | 0.9 | overflow best 0.1431 last 0.1431 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2094029 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8987 last 0.8987 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4139/4139 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-2220702 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.3 | overflow best 0.4299 last 0.4299 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (773/773 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-2561084 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 1333 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line -0.0 h ago (5453/5453 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2689337 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 576 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4049157 | col_h9_r0_p4__t1 | tt_setup_repair | 1.6 | repair_TNS best 108297 last 108297 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1224632 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-582343 | col_h9_r1__t1 | tt_setup_repair | 1.1 | repair_TNS best 192927 last 192927 rows 15 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1231460 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2751885 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.4561 last 0.4561 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-2729160 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 1334 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 138172 last 138172 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | postcts_gate_TT | 12.5 | last meaningful line 0.2 h ago (2684/2684 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.3 | last meaningful line 2.0 h ago (47/47 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2867824 | kv3_hgi_v8 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (12859/12859 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 3.7 | repair_TNS best 236349 last 236349 rows 435 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-1070786 | kv3_pv_v2ne | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3ne-753437 | kv3_pv_v3ne | 3_4_place_resized | 1.0 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5e-370334 | kv3_pv_v5e | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v5n-692457 | kv3_pv_v5n | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (375/375 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.2 | last meaningful line 0.0 h ago (983/983 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-3560815 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.9 | repair_TNS best 476797 last 476797 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | hat_gate_after_TT | 3.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-4029819 | ot_s81sl_leaf__t34 | pregrt_ff_hold | 1.6 | repair_TNS best 36702 last 36702 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t35-3567069 | ot_s81sl_leaf__t35 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (277/1283 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8360/8360 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-2425871 | ot_s81sl_leaf__t70 | pregrt_ff_hold | 2.5 | repair_TNS best 1.03762e+06 last 1.03762e+06 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-serdes__t16-750574 | serdes__t16 | 3_3_place_gp | 1.0 | overflow best 0.4486 last 0.4486 rows 87 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.7 | overflow best 0.2983 last 0.4686 rows 421 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-902345 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 1.0 | repair_Remaining best 230447 last 230447 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 5_1_grt | 3.9 | last meaningful line 0.2 h ago (2712/2762 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1942044-8462 | 1942044 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | tiles_head_r21_native_tiles_t12_27 | tiles_head_r21_native_tiles_t12_27 | drt | 0.5 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t15_2 | tiles_head_r21_native_tiles_t15_2 | drt | 0.4 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | tt_setup_repair | 3.1 | repair_TNS best 16476.4 last 16476.4 rows 64 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 1.5 h ago (70/108 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 1.5 h ago (70/122 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.7 | last meaningful line 1.5 h ago (70/108 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 34790.9 last 34790.9 rows 63 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | pregrt_ff_hold | 2.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 48098.6 last 48098.6 rows 454 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 17991 last 17991 rows 20 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 73441.5 last 73441.5 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_1_grt | 4.9 | repair_TNS best 611.843 last 611.843 rows 88 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 5_1_grt | 4.9 | repair_TNS best 611.843 last 611.843 rows 86 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 16.5 | drt_violations best 18786 last 18786 rows 2 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (305/1314 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-418536 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 1.0 h ago (78/78 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-228430 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 4.9 | last meaningful line 0.3 h ago (309/1315 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | pregrt_ff_hold | 9.3 | repair_TNS best 171128 last 171128 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (11246/11246 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_1_grt | 6.0 | repair_Remaining best 255857 last 255857 rows 189 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_2_route | 12.9 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 10.9 | drt_violations best 21270 last 21270 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | otc-3442398-8633 | 3442398 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7123/7123 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 8275.17 last 8275.17 rows 183 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 188130 last 188130 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 15161 last 15161 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_LP__t2-2623860 | dsdv_slice_lepw_mus_LP__t2 | 3_3_place_gp | 0.7 | overflow best 0.6409 last 0.6409 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | pregrt_ff_hold | 8.7 | repair_TNS best 16088.5 last 16088.5 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-2185277 | kv3_sys_c | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | generate_abstract | 9.9 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 11.2 | drt_violations best 17501 last 17501 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-3042542-8097 | 3042542 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3094997-11842 | 3094997 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 17.1 | last meaningful line 0.0 h ago (3827/3833 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 19.5 | last meaningful line 2.0 h ago (1285/2327 lines) | YOUNG: evidence 2.4 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3790887 | col_h10_r2__t1 | 3_3_place_gp | 0.1 | overflow best 0.4493 last 0.4517 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3668525 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 83434.5 last 83434.5 rows 142 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2827667 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 3643.23 last 3643.23 rows 126 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3721980 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 118382 last 118382 rows 144 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 24096.9 last 24096.9 rows 611 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3649505 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 72295.4 last 72295.4 rows 156 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | hat_gate_before_TT | 10.4 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 4.1 | repair_Violations best 2189 last 2209 rows 143 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (5428/5428 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-3827337 | ot_s81sl_leaf__t32 | tt_setup_repair | 1.6 | repair_Violations best 1317 last 1317 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-1089690 | serdes__t15 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-635805 | sle_ctl | 3_3_place_gp | 1.3 | overflow best 0.1578 last 0.2708 rows 60 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (7304/7304 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (1095/1112 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5820/5821 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 5.6 | last meaningful line 0.2 h ago (5598/5598 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cldc737267-2780454 | slw_hc2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9875 last 0.9875 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (5404/5404 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (8947/8947 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-base-41846 | eco2-base | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | eco2-fin-2597655 | eco2-fin | 6_report | 0.5 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2660948-6313 | 2660948 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3890581-13586 | 3890581 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.3 h ago (70/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6559/6559 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4110484 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 182355 last 182355 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-897893 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 27734.8 last 27734.8 rows 431 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_m-781339 | col_m | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 7.2 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.2 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3997137 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-248813 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 5.5 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-469439 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3941881 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3581892 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 4.0 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-1989275 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.7 | overflow best 0.7431 last 0.8629 rows 30 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | pregrt_ff_hold | 3.8 | repair_TNS best 56286.7 last 56286.7 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-148282 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 5.6 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 16.5 | last meaningful line 1.8 h ago (323/1331 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| epyc9 | dpkit-kv3_pc_v3-405097 | kv3_pc_v3 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 4_1_cts | 2.6 | last meaningful line 0.2 h ago (10361/10361 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | pregrt_ff_hold | 5.4 | repair_TNS best 94861.6 last 94861.6 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (7321/7321 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | pregrt_ff_hold | 5.3 | repair_TNS best 124347 last 124347 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | tt_setup_repair | 2.6 | last meaningful line 0.0 h ago (1283/1283 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-1421868 | ot_s81sl_leaf__t10 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-296509 | ot_s81sl_leaf__t31 | 3_3_place_gp | 1.3 | overflow best 0.3794 last 0.3794 rows 33 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t4-1401906 | ot_s81sl_leaf__t4 | 5_1_grt | 2.9 | last meaningful line 0.7 h ago (277/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-331548 | ot_s81sl_leaf__t45 | 3_3_place_gp | 1.3 | overflow best 0.2481 last 0.2481 rows 40 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (10877/10877 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1401987 | ot_s81sl_leaf__t74 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (277/279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (11135/11135 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-seqhost__t1-3895233 | seqhost__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 5_2_route | 7.9 | drt_violations best 2141 last 2141 rows 2 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8646/8646 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t15_25 | tiles_head_r21_native_tiles_t15_25 | drt | 0.4 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t16_26 | tiles_head_r21_native_tiles_t16_26 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01-3746369 | cbf_q01 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | tt_setup_repair | 2.0 | repair_Viol best 32 last 32 rows 50 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-cbn_q01__cldd6ea846-1614620 | cbn_q01 | 3_4_place_resized | 1.1 | last meaningful line 0.2 h ago (30/30 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_2_route | 10.7 | drt_violations best 4406 last 4406 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | 3_3_place_gp | 0.7 | overflow best 0.4157 last 0.4164 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.2 | last meaningful line 2.0 h ago (71/113 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 1.0 h ago (70/85 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 11.5 | drt_violations best 98676 last 98676 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 163496 last 163496 rows 81 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 142621 last 142621 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 149088 last 149088 rows 115 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 76638.4 last 76638.4 rows 166 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 27698.3 last 27698.3 rows 467 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 11.2 | drt_violations best 95085 last 95085 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5452/5452 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 1021.78 last 1021.78 rows 108 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 44038.3 last 44038.3 rows 575 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | tt_setup_repair | 2.3 | repair_TNS best 595.511 last 595.511 rows 42 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 4.6 | overflow best 0.5889 last 0.7306 rows 50 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3521685 | kv3_pc_v1 | 3_5_place_dp | 4.2 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12-1305671 | kv3_pv_v12 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 3_3_place_gp | 3.1 | overflow best 0.0985 last 0.0985 rows 42 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | tt_setup_repair | 7.3 | repair_TNS best 11184.8 last 11184.8 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-1975346 | serdes__t12 | pregrt_ff_hold | 2.5 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 6_report | 11.6 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | abstract_exact | 11.6 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | generate_abstract | 10.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 11.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_1_grt | 11.2 | last meaningful line 0.1 h ago (1886/1936 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (1314/1670 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 11.2 | drt_violations best 38253 last 38253 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | merged_gds_drc | 17.4 |  | NO-DATA: empty log |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-2111720 | col_h9_r2__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-1742704 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-1713452 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7253/7253 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | tt_setup_repair | 2.9 | repair_TNS best 390.51 last 390.51 rows 383 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 13.2 | last meaningful line 1.5 h ago (281/1309 lines) | YOUNG: evidence 1.8 h < 6 h |  |
| intel2 | eco2-base-14875 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | eco2-base-2210391 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1225106-13596 | 1225106 | signoff | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 10.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 16.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 17.3 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 9.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | acl-1435317 | acl | - | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 11.6 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 8.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-936172 | acl | - | 3.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 26.2 | repair_TNS best 63311.9 last 63311.9 rows 9 | before-window best 67234.7, window best 63311.9 | PROGRESS: repair_TNS improved 5.8 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2165406 | col_h9_r1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 16.0 | drt_violations best 3 last 3 rows 52 | before-window best 16058, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 14.5 | drt_violations best 1 last 1 rows 51 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | tt_setup_repair | 2.2 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t3-342926 | serdes__t3 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 19.8 | drt_violations best 488 last 1061 rows 38 | before-window best 488, window best 761 | PROGRESS: drt_violations: falling inside the active iteration (1061 -> 1015) |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 9.4 | last meaningful line 0.2 h ago (14186/14186 lines) | PROGRESS: log still growing |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 5_1_grt | 2.7 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 17.3 | drt_violations best 8761 last 8761 rows 9 | before-window best 164869, window best 8761 | PROGRESS: drt_violations improved 94.7 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 17.4 | drt_violations best 4186 last 4186 rows 11 | before-window best 170569, window best 4186 | PROGRESS: drt_violations improved 97.5 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 19.9 | drt_violations best 12196 last 12196 rows 11 | before-window best 32820, window best 12196 | PROGRESS: drt_violations improved 62.8 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 13.9 | drt_violations best 3524 last 3524 rows 16 | before-window best 78856, window best 3524 | PROGRESS: drt_violations improved 95.5 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 12.8 | drt_violations best 99536 last 99536 rows 1 | before-window best 99536, window best 99536 | PROGRESS: drt_violations: active iteration at 38498 < best completed total 99536 (in-itera |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 111560 last 111560 rows 1 | before-window best 111560, window best 111560 | PROGRESS: drt_violations: active iteration at 47525 < best completed total 111560 (in-iter |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 14.3 | drt_violations best 29105 last 29105 rows 2 | before-window best 111560, window best 29105 | PROGRESS: drt_violations improved 73.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 14.2 | drt_violations best 21252 last 21252 rows 2 | before-window best 99831, window best 21252 | PROGRESS: drt_violations improved 78.7 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 13.2 | drt_violations best 22843 last 22843 rows 2 | before-window best 101163, window best 22843 | PROGRESS: drt_violations improved 77.4 % in window |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 13.7 | drt_violations best 2 last 2 rows 54 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 13.7 | drt_violations best 407 last 2217 rows 26 | before-window best 407, window best 432 | PROGRESS: drt_violations: falling inside the active iteration (2217 -> 1359) |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_2_route | 9.7 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 24.1 | drt_violations best 14 last 14 rows 17 | before-window best 276145, window best 14 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 19.5 | drt_violations best 9354 last 9354 rows 9 | before-window best 179943, window best 9354 | PROGRESS: drt_violations improved 94.8 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3412213 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1639123 | col_h10_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 19.1 | repair_TNS best 0 last 0 rows 20 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-20154 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 0 last 0 rows 24 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1818840 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | postcts_gate_FF | 7.6 | last meaningful line 0.2 h ago (36/36 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 28.0 | drt_violations best 16 last 16 rows 53 | before-window best 28, window best 16 | PROGRESS: drt_violations improved 42.9 % in window |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 9 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3692691 | col_h9_r2__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 10.9 | drt_violations best 2126 last 2126 rows 4 | before-window best 112687, window best 2126 | PROGRESS: drt_violations improved 98.1 % in window |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 16 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 19.5 | drt_violations best 29 last 29 rows 15 | before-window best 239535, window best 29 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 13.2 | last meaningful line 0.0 h ago (2247/2251 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 13.1 | repair_TNS best 0 last 0 rows 15 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

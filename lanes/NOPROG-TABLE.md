# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 17, 'UNSIGNABLE': 2, 'GRT-LABEL': 16, 'YOUNG': 209, 'NO-DATA': 13, 'KEEP': 7, 'EXCLUDED': 1, 'PROGRESS': 40}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 17.1 | last meaningful line 13.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 17.1 | last meaningful line 13.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 13.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 20.3 | drt_violations best 488 last 955 rows 39 | before-window best 488, window best 761 | NO-PROGRESS: drt_violations best 761 vs 488 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (TOOLCRASH decides; neve |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 28.3 | drt_violations best 4 last 4 rows 53 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | pregrt_ff_hold | 10.1 | repair_TNS best 171128 last 171128 rows 1 | before-window best 171128, window best 171128 | NO-PROGRESS: repair_TNS best 171128 vs 171128 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 10.1 | last meaningful line 9.5 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2792057 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 418.413 last 418.413 rows 1 | before-window best 418.413, window best 418.413 | NO-PROGRESS: repair_TNS best 418.413 vs 418.413 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-935804 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 53969.6 last 53969.6 rows 1 | before-window best 53969.6, window best 53969.6 | NO-PROGRESS: repair_TNS best 53969.6 vs 53969.6 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | tt_setup_repair_grt | 20.5 | repair_Remaining best 271368 last 271368 rows 185 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -495.84 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 20.6 | grt rounds 2 overflow 5:43550 -> 10:35409 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -373.38 ps (< -300, gate TT >= -42); job age 20 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 10.2 | last meaningful line 9.8 h ago (1514/1514 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 28.5 | last meaningful line 19.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 19.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 13.7 | last meaningful line 9.0 h ago (285/1321 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 13.6 | repair_Viol best 117 last 117 rows 13 | before-window best 117, window best 117 | NO-PROGRESS: repair_Viol best 117 vs 117 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 13.7 | last meaningful line 11.0 h ago (281/1333 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 13.6 | last meaningful line 10.0 h ago (282/1318 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.7 | last meaningful line 14.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 16.6 | last meaningful line 13.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 5_1_grt | 11.2 | grt rounds 5 overflow 5:110203 -> 10:2081 -> 15:1729 -> 20:1760 -> 25:2178 | GRT-LABEL: DESIGN-FAIL: overflow 2081 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 29.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v2__cl2862d491-2381677 | kv3_hgi_v2 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v4-1002858 | kv3_hgi_v4 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:27044 -> 10:17771 | GRT-LABEL: DESIGN-FAIL: overflow 17771 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 9.8 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 12.1 | grt rounds 2 overflow 5:74452 -> 10:56478 | GRT-LABEL: DESIGN-FAIL: overflow 56478 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 20.3 | grt rounds 7 overflow 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 23.5 | grt rounds 6 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | 5_1_grt | 9.9 | grt rounds 3 overflow 5:105269 -> 10:3677 -> 15:2547 | GRT-LABEL: DESIGN-FAIL: overflow 3677 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | 5_1_grt | 11.1 | grt rounds 5 overflow 5:109798 -> 10:2184 -> 15:1850 -> 20:1864 -> 25:2228 | GRT-LABEL: DESIGN-FAIL: overflow 2184 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 11.2 | grt rounds 4 overflow 5:109699 -> 10:7970 -> 15:6198 -> 20:5894 | GRT-LABEL: DESIGN-FAIL: overflow 7970 at round 10 > 1000 |  |
| epyc8 | dpkit-kit-1506383 | kit | 5_1_grt | 10.7 | grt rounds 2 overflow 5:14034 -> 10:4928 | GRT-LABEL: DESIGN-FAIL: overflow 4928 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 20.4 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1149642 | kv3_hgi_v2 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 5_1_grt | 8.0 | grt rounds 4 overflow 5:21119 -> 10:6456 -> 15:3387 -> 20:3027 | GRT-LABEL: DESIGN-FAIL: overflow 6456 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi-1582635 | kv3_hgi | 5_1_grt | 3.4 | grt rounds 2 overflow 5:21685 -> 10:15888 | GRT-LABEL: DESIGN-FAIL: overflow 15888 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-2405646 | cbf_q00_s2 | 3_3_place_gp | 0.6 | overflow best 0.1465 last 0.1465 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_2_route | 11.9 | drt_violations best 177 last 177 rows 5 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-7056 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 28024.4 last 28024.4 rows 391 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3645578 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 24904.8 last 24904.8 rows 553 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3654052 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_Violations best 153 last 153 rows 20 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-303469 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-906602 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 196338 last 196338 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3630932 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 52236.9 last 52236.9 rows 566 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3848431 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-1650463 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-3513991 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3431569 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-750770 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_TNS best 46843.7 last 46843.7 rows 525 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | 5_2_route | 9.1 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v7-3504416 | kv3_hgi_v7 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | pregrt_ff_hold | 8.2 | repair_TNS best 125213 last 125213 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | tt_setup_repair_grt | 11.3 | repair_Violations best 133 last 133 rows 151 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-5199 | sle_sc_v1 | tt_setup_repair | 2.2 | repair_Violations best 1098 last 1098 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 5_2_route | 11.4 | drt_violations best 27840 last 27840 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1732734 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 1.3 h ago (50/50 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | eco2-base-552996 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2891924-10531 | 2891924 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3185502_ff_49123 | so_3185502_ff_49123 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_3185502_tt_49123 | so_3185502_tt_49123 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2828279 | cbf_q00 | 3_3_place_gp | 0.5 | overflow best 0.3475 last 0.3475 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2094029 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.8 | overflow best 0.1986 last 0.1986 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1732606 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (72/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2233248 | col_h9_r0_p1__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6828/6828 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6411/6411 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1253/1253 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-2561084 | col_h9_r0_p2__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6795/6795 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2689337 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.6 | overflow best 0.1962 last 0.1962 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3824873 | col_h9_r0_p3__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (272/272 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4049157 | col_h9_r0_p4__t1 | tt_setup_repair | 2.1 | repair_TNS best 8328.94 last 8328.94 rows 328 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-582343 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 78734.2 last 78734.2 rows 298 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1867742 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 7929.08 last 7929.08 rows 185 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-1756929 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 48734.2 last 48734.2 rows 227 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-1232770 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 27471.5 last 27471.5 rows 445 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | postcts_gate_FF | 13.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.8 | last meaningful line 2.5 h ago (47/47 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2867824 | kv3_hgi_v8 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1747135 | kv3_pv_v12e | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (12865/12865 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | tt_setup_repair | 4.2 | repair_TNS best 162789 last 162789 rows 582 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.7 | last meaningful line 0.0 h ago (1032/1032 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t4-3560815 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (278/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-779268 | ot_s81sl_leaf__t31 | postcts_gate_FF | 4.3 | last meaningful line 0.0 h ago (661/661 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-4029819 | ot_s81sl_leaf__t34 | pregrt_ff_hold | 2.1 | repair_TNS best 801340 last 801340 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-3074442 | ot_s81sl_leaf__t52 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2976310 | ot_s81sl_leaf__t55 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-556227 | ot_s81sl_leaf__t55 | pregrt_ff_hold | 1.7 | repair_TNS best 46010.9 last 46010.9 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-2425871 | ot_s81sl_leaf__t70 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-3086742 | ot_s81sl_leaf__t70 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl67389ecd-3803843 | sle_st_a_v1 | postplace_setup | 0.0 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3840540 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 2.2 | overflow best 0.2983 last 0.4727 rows 591 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-902345 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-536692 | tt_ctlm | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3868538-16484 | 3868538 | 3_5_place_dp | 0.0 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t24_25 | tiles_head_r21_native_tiles_t24_25 | drt | 0.0 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t24_3 | tiles_head_r21_native_tiles_t24_3 | drt | 0.5 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-973002 | cbf_q11 | hat_gate_after_TT | 3.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbn_q01__clab6e67f2-340800 | cbn_q01 | pregrt_ff_hold | 3.8 | repair_TNS best 132936 last 132936 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-cbn_q11__cl49ae4555-985493 | cbn_q11 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 2.3 h ago (70/108 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2413286 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 2.3 h ago (70/123 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-988186 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.4 | last meaningful line 2.3 h ago (70/108 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-1061065 | col_h10_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-987372 | col_h10_r2__t1 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (2315/3388 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2706739 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 7443.96 last 7443.96 rows 242 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1066108 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1173760 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.1 h ago (2319/3529 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (3585/3601 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 17.3 | drt_violations best 16 last 16 rows 49 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 5_1_grt | 5.7 | last meaningful line 1.3 h ago (318/1326 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 9.4 | last meaningful line 1.0 h ago (308/1317 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 5_1_grt | 5.7 | last meaningful line 1.0 h ago (309/1319 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-835524 | kv3_pv_v7e | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (11312/11312 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1925/1931 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_2_route | 13.7 | last meaningful line 0.1 h ago (297/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 11.7 | drt_violations best 6327 last 6327 rows 4 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3388397 | col_h10_r0_p1__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (1619/1619 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 0.5 h ago (72/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3945540 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2228643 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-4727 | col_h9_r2__t1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2013798 | col_h9_r2__t1 | tt_setup_repair | 2.1 | repair_TNS best 52503.8 last 52503.8 rows 636 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | 5_2_route | 12.3 | drt_violations best 32 last 32 rows 13 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_3_fillcell | 15.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p3__r81da466fe-3469377 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6889/6889 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v5-3501539 | kv3_hgi_v5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6128/6128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | pregrt_ff_hold | 9.4 | repair_TNS best 16088.5 last 16088.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | abstract_exact | 10.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | eco2-base-3351420 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-3540114 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-4100632-27083 | 4100632 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | hat_gate_after_FF | 17.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 19.8 | last meaningful line 2.3 h ago (1285/2330 lines) | YOUNG: evidence 2.6 h < 6 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-6909 | col_h10_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-183721 | col_h9_r0_p2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3668525 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 35372.1 last 35372.1 rows 281 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2827667 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-1517015 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-21403 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 255 last 255 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3721980 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 67011.2 last 67011.2 rows 282 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1672554 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 3069.91 last 3069.91 rows 143 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-3649505 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 34134.6 last 34134.6 rows 286 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3008102 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2910520 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3969956 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5352/5352 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3215514 | col_h9_r2__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-1789250 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (182/182 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-4098564 | kv3_hgi_v2 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (302/1308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2690280 | kv3_pv | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5538/5538 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-3607688 | kv3_pv_v1e | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7014/7014 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-3827337 | ot_s81sl_leaf__t32 | pregrt_ff_hold | 1.9 | repair_TNS best 29906.5 last 29906.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-1089690 | serdes__t15 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (294/1298 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-635805 | sle_ctl | 3_3_place_gp | 1.5 | overflow best 0.0976 last 0.0999 rows 92 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1319659 | sle_hc0 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (7322/7322 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | tt_setup_repair_grt | 6.6 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5878/5878 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (5762/5762 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cldc737267-2780454 | slw_hc2 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1468582 | slw_hc3 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (5557/5557 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-4008341 | slw_st_b_v1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (8997/8997 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | eco2-base-41846 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-469739-17648 | 469739 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-4154903 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.0 | last meaningful line 0.8 h ago (70/83 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1639123 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (70/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | tt_setup_repair_grt | 19.6 | last meaningful line -0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-819690 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.1 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-3173141 | col_h9_r1__t1 | 3_3_place_gp | 0.1 | overflow best 0.5214 last 0.5214 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-4110484 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 73586.2 last 73586.2 rows 318 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-897893 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 46256.3 last 46256.3 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-20154 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-109072 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_m-781339 | col_m | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (201/207 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-559574 | dsdv_slice_c1x_C__t3 | selrange | 1.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.7 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3997137 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 4.3 | overflow best 0.5644 last 0.6968 rows 54 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3941881 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 4.3 | overflow best 0.5926 last 0.6912 rows 54 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3581892 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 4.5 | overflow best 0.1972 last 0.1999 rows 72 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-1989275 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 5.2 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-4098301 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-3125047 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 17.0 | last meaningful line 2.3 h ago (323/1332 lines) | YOUNG: evidence 3.0 h < 6 h |  |
| epyc9 | dpkit-kv3_pc_v3-405097 | kv3_pc_v3 | 3_3_place_gp | 1.8 | overflow best 0.0992 last 0.0992 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (10388/10388 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | pregrt_ff_hold | 5.9 | repair_TNS best 94861.6 last 94861.6 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3875925 | kv3_pv_v4e | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (7375/7375 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3203131 | kv3_pv_v6ne | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | pregrt_ff_hold | 5.8 | repair_TNS best 124347 last 124347 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t1-2004223 | ot_s81sl_leaf__t1 | pregrt_ff_hold | 3.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-1421868 | ot_s81sl_leaf__t10 | 5_1_grt | 3.4 | last meaningful line 0.3 h ago (277/1284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-3120806 | ot_s81sl_leaf__t31 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3255297 | ot_s81sl_leaf__t45 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2877905 | ot_s81sl_leaf__t6 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-2009654 | ot_s81sl_leaf__t62 | pregrt_ff_hold | 3.1 | repair_TNS best 53263.6 last 53263.6 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1401987 | ot_s81sl_leaf__t74 | 5_1_grt | 3.4 | last meaningful line 0.5 h ago (277/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-1998172 | ot_s81sl_leaf__t75 | tt_setup_repair | 3.2 | repair_Remaining best 153946 last 153946 rows 215 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-seqhost__t1-2924133 | seqhost__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_2_route | 8.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3194292 | sle_st_a_v2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | 6_report | 8.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-271454 | slw_st_a_v2 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t11_26 | tiles_head_r21_native_tiles_t11_26 | drt | 0.3 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t15_25 | tiles_head_r21_native_tiles_t15_25 | drt | 0.9 | last meaningful line 0.0 h ago (738/738 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 5_2_route | 11.2 | drt_violations best 204 last 204 rows 4 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3667044 | col_h10_r0_p4__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (350/350 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3376907 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-822978 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.7 | last meaningful line 2.5 h ago (71/124 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2528254 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 1.5 h ago (70/103 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-786285 | col_h10_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 2008 last 2008 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_2_route | 12.0 | drt_violations best 98676 last 98676 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2635997 | col_h9_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 98161.7 last 98161.7 rows 110 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2042504 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 94333.6 last 94333.6 rows 242 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2206261 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 69642.9 last 69642.9 rows 176 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2133431 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 83126.9 last 83126.9 rows 282 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1888553 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 30582.3 last 30582.3 rows 353 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3882118 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-737262 | col_h9_r1__t1 | tt_setup_repair | 3.8 | repair_TNS best 7718.6 last 7718.6 rows 89 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_2_route | 11.7 | drt_violations best 95085 last 95085 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-4009467 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 98622.3 last 98622.3 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-2058171 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2121347 | col_h9_r2__t1 | tt_setup_repair | 2.9 | repair_TNS best 16361.5 last 16361.5 rows 100 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3692691 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 127081 last 127081 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2215718 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3947888 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.3662 last 0.3765 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2179202 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 5.1 | overflow best 0.1982 last 0.9818 rows 410 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3521685 | kv3_pc_v1 | 3_5_place_dp | 4.7 | last meaningful line 1.8 h ago (67/67 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12-1305671 | kv3_pv_v12 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v1n-964269 | kv3_pv_v1n | 3_4_place_resized | 3.6 | last meaningful line 0.0 h ago (609/609 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | tt_setup_repair | 7.8 | repair_TNS best 3822.14 last 3822.14 rows 153 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6327/6327 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-serdes__t12-1975346 | serdes__t12 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | generate_abstract | 12.1 | last meaningful line 0.1 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | abstract_exact | 12.1 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | abstract_exact | 11.0 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_1_grt | 12.2 | last meaningful line 0.5 h ago (304/1311 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_1_grt | 11.7 | last meaningful line 0.0 h ago (1946/1981 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2078159 | slw_su_l1 | hat_gate_before_FF | 2.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 11.7 | drt_violations best 26029 last 26029 rows 3 | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel1 | otc-3090683-10642 | 3090683 | signoff | 1.3 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1878785 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-2111720 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-516395 | dsdv_slice_lepe_nh_mus_LP__t1 | hat_gate_before_TT | 4.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | tt_setup_repair | 3.4 | repair_TNS best 195.721 last 195.721 rows 647 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 13.7 | last meaningful line 2.0 h ago (281/1313 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | tt_setup_repair_grt | 13.7 | last meaningful line 0.0 h ago (982/982 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | eco2-base-14875 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | eco2-base-2210391 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | otc-1225106-13596 | 1225106 | signoff | 1.5 | last meaningful line 1.4 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_3126611_ff_31331 | so_3126611_ff_31331 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_3126611_tt_31331 | so_3126611_tt_31331 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 11.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 5_1_grt | 17.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 18.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_2_route | 10.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_2_route | 12.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 8.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2745397 | col_h10_r2__t1 | 4_1_cts | 0.3 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 26.7 | repair_TNS best 61904.9 last 61904.9 rows 12 | before-window best 67234.7, window best 61904.9 | PROGRESS: repair_TNS improved 7.9 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 16.5 | drt_violations best 3 last 3 rows 52 | before-window best 728, window best 3 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 1 last 1 rows 51 | before-window best 101163, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | dpkit-serdes__t3-342926 | serdes__t3 | 4_1_cts | 2.0 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-783255 | sle_st_a_v2 | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_2_route | 11.8 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 17.2 | last meaningful line 0.1 h ago (112/112 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2767856 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1224632 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2862558 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1231460 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 9.9 | last meaningful line 0.5 h ago (14186/14186 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t16-750574 | serdes__t16 | 3_5_place_dp | 1.5 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 18.0 | drt_violations best 5978 last 5978 rows 11 | before-window best 164869, window best 5978 | PROGRESS: drt_violations improved 96.4 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 18.2 | drt_violations best 1730 last 1730 rows 13 | before-window best 170569, window best 1730 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1010296 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 20.7 | drt_violations best 9232 last 9232 rows 12 | before-window best 25930, window best 9232 | PROGRESS: drt_violations improved 64.4 % in window |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 14.7 | drt_violations best 2887 last 2887 rows 17 | before-window best 23763, window best 2887 | PROGRESS: drt_violations improved 87.9 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3657632 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-3694870 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 13.5 | drt_violations best 13187 last 13187 rows 3 | before-window best 99536, window best 13187 | PROGRESS: drt_violations improved 86.8 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 18516 last 18516 rows 3 | before-window best 111560, window best 18516 | PROGRESS: drt_violations improved 83.4 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 15.0 | drt_violations best 6251 last 6251 rows 4 | before-window best 111560, window best 6251 | PROGRESS: drt_violations improved 94.4 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 14.0 | drt_violations best 534 last 534 rows 6 | before-window best 101163, window best 534 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 14.4 | drt_violations best 2 last 2 rows 54 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 12.0 | drt_violations best 17501 last 17501 rows 1 | before-window best 17501, window best 17501 | PROGRESS: drt_violations: active iteration at 9395 < best completed total 17501 (in-iterat |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | pregrt_ff_hold | 7.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 24.4 | drt_violations best 2 last 2 rows 27 | before-window best 276145, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-3435843 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 19.8 | drt_violations best 8542 last 8542 rows 10 | before-window best 179943, window best 8542 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3412213 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 20.2 | last meaningful line 0.1 h ago (114/114 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1818840 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 28.5 | drt_violations best 16 last 16 rows 53 | before-window best 24, window best 16 | PROGRESS: drt_violations improved 33.3 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1818637 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-1686884 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 11.4 | drt_violations best 100 last 100 rows 12 | before-window best 112687, window best 100 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel2 | dpkit-kv3_pv_v6e-1603553 | kv3_pv_v6e | tt_setup_repair | 3.4 | repair_TNS best 0 last 0 rows 151 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 20.0 | drt_violations best 27 last 27 rows 17 | before-window best 239535, window best 27 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 13.7 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

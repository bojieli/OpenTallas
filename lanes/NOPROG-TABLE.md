# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-02 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'UNSIGNABLE': 3, 'GRT-LABEL': 23, 'YOUNG': 192, 'NO-DATA': 4, 'KEEP': 6, 'EXCLUDED': 16, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 12.1 | last meaningful line 8.3 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 12.2 | last meaningful line 8.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 12.1 | last meaningful line 8.8 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 12.2 | last meaningful line 8.5 h ago (61/61 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 15.3 | drt_violations best 488 last 767 rows 31 | before-window best 488, window best 488 | NO-PROGRESS: drt_violations best 488 vs 488 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (TOOLCRASH decides; neve |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 23.3 | drt_violations best 4 last 4 rows 51 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-CRS4 decides; never |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 15.3 | drt_violations best 1 last 1 rows 51 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-908166 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1715426 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best 172512 | NO-PROGRESS: repair_TNS best 172512 vs 172512 before window: < 2 % in 2.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 15.5 | last meaningful line 12.0 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 17.3 | grt rounds 2 overflow 5:43265 -> 10:35019 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -425.43 ps (< -300, gate TT >= -42); job age 17 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair_grt | 11.8 | last meaningful line 0.0 h ago (48/48 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -568.68 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v5n-2380744 | kv3_pv_v5n | tt_setup_repair | 5.7 | repair_TNS best 6837.2 last 6837.2 rows 140 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -322.40 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 14040.2 last 14040.2 rows 1 | before-window best 14040.2, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 23.5 | last meaningful line 14.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 14.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.7 | last meaningful line 9.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 11.6 | last meaningful line 8.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kit-3606539 | kit | 5_1_grt | 5.6 | grt rounds 2 overflow 5:55270 -> 10:14024 | GRT-LABEL: DESIGN-FAIL: overflow 14024 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 5_1_grt | 6.3 | grt rounds 2 overflow 5:96655 -> 10:62469 | GRT-LABEL: DESIGN-FAIL: overflow 62469 at round 10 > 1000 |  |
| epyc10 | dpkit-serdes__t16-3482738 | serdes__t16 | 5_1_grt | 5.7 | grt rounds 4 overflow 5:72475 -> 10:42194 -> 15:25005 -> 20:20438 | GRT-LABEL: DESIGN-FAIL: overflow 42194 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 5_1_grt | 8.0 | grt rounds 2 overflow 5:22615 -> 10:6397 | GRT-LABEL: DESIGN-FAIL: overflow 6397 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 9.3 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 21.5 | grt rounds 2 overflow 5:41617 -> 10:35459 | GRT-LABEL: DESIGN-FAIL: overflow 35459 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 24.0 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-2330289 | kv3_hgi_v6 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:44744 -> 10:36164 | GRT-LABEL: DESIGN-FAIL: overflow 36164 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 7.1 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 15.3 | grt rounds 6 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 -> 25:6642 -> 30:3444 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 18.7 | grt rounds 5 overflow 5:125127 -> 10:12441 -> 15:8129 -> 20:7563 -> 25:7290 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 15.7 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 15.8 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 15.7 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 16.2 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 12.0 | grt rounds 2 overflow 5:40192 -> 10:33211 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-serdes__t13-170965 | serdes__t13 | 5_1_grt | 3.1 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:60344 -> 10:55082 | GRT-LABEL: DESIGN-FAIL: overflow 55082 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 18.1 | grt rounds 2 overflow 5:48111 -> 10:43461 | GRT-LABEL: DESIGN-FAIL: overflow 43461 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 22.1 | grt rounds 2 overflow 5:58755 -> 10:45182 | GRT-LABEL: DESIGN-FAIL: overflow 45182 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 5_1_grt | 8.7 | grt rounds 4 overflow 5:58162 -> 10:21815 -> 15:13056 -> 20:12167 | GRT-LABEL: DESIGN-FAIL: overflow 21815 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 8.7 | grt rounds 4 overflow 5:20452 -> 10:6909 -> 15:3559 -> 20:2970 | GRT-LABEL: DESIGN-FAIL: overflow 6909 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 8.6 | grt rounds 5 overflow 5:31115 -> 10:12530 -> 15:8028 -> 20:6184 -> 25:3282 | GRT-LABEL: DESIGN-FAIL: overflow 12530 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-1661755 | cbn_q11 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 59221.3 last 59221.3 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2337839 | col_h10_r1__t1 | 3_5_place_dp | 0.8 | repair_Violations best 567425 last 567425 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.2 | repair_TNS best 87626.6 last 87626.6 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | 5_1_grt | 6.9 | last meaningful line 0.2 h ago (3731/3763 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_2_route | 11.5 | drt_violations best 3 last 3 rows 40 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | generate_abstract | 11.1 | last meaningful line -0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_3_fillcell | 11.8 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_2_route | 10.0 | drt_violations best 210 last 210 rows 9 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi-1266022 | kv3_hgi | hat_gate_before_FF | 4.1 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v4-1240566 | kv3_hgi_v4 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2354805 | kv3_pv_v2 | tt_setup_repair | 3.2 | repair_TNS best 490769 last 490769 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v6e-1269936 | kv3_pv_v6e | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t3-1070108 | serdes__t3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.1983 last 0.1983 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | generate_abstract | 7.1 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 5_2_route | 6.8 | drt_violations best 49427 last 49427 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 5_2_route | 7.3 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | postcts_gate_TT | 6.4 | last meaningful line 0.2 h ago (65294/65294 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 5_2_route | 6.8 | drt_violations best 167 last 167 rows 4 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_2_route | 7.5 | drt_violations best 28077 last 28077 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-2511019 | slw_hc3 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-310067 | slw_su_c | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2214678-14166 | 2214678 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-3687299-30250 | 3687299 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 5_2_route | 9.5 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-946249 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 120562 last 120562 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | postcts_gate_FF | 14.5 | last meaningful line 0.1 h ago (2684/2684 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-994814 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-3860850 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 2.6 | last meaningful line 0.1 h ago (480/480 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-3964436 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 2.6 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1508627 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.5 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2852811 | kv3_hub_Wi | 4_1_cts | 4.9 | last meaningful line 0.3 h ago (12473/12473 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-1357216 | kv3_pv_v12e | 3_3_place_gp | 1.6 | overflow best 0.0999 last 0.0999 rows 45 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v2-1226160 | kv3_pv_v2 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2n-1475378 | kv3_pv_v2n | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (324/324 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 5_2_route | 6.3 | drt_violations best 3624 last 3624 rows 2 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 5_2_route | 6.3 | drt_violations best 14622 last 14622 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1013561-15630 | 1013561 | signoff | 1.8 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3163901-8438 | 3163901 | parent_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3243531-12244 | 3243531 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3243532-9529 | 3243532 | macros_only_2 | 0.4 | last meaningful line 0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | s81-linkfit2-kit | s81-linkfit2-kit | - | 1.4 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1777745 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1049260 | col_h9_r0_p1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 94834.6 last 94834.6 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3355009 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3363365 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.5 h ago (72/81 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv35382794-1498262 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 236335 last 236335 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 13.0 | drt_violations best 47899 last 47899 rows 2 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1297013 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_2_route | 13.2 | drt_violations best 47756 last 47756 rows 2 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3343229 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 28672.7 last 28672.7 rows 341 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-395565 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 72085.9 last 72085.9 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-405996 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 117168 last 117168 rows 72 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3347864 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 66178.2 last 66178.2 rows 375 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3352957 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 30052 last 30052 rows 327 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3417533 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 11575.7 last 11575.7 rows 107 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-719025 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 59136.1 last 59136.1 rows 362 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | 5_2_route | 10.1 | drt_violations best 14903 last 14903 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-1867489 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 12.3 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-1756774 | kv3_hg_v1p6 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (8182/8182 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-217661 | kv3_hgi_v3 | 5_1_grt | 4.4 | last meaningful line 1.5 h ago (304/1314 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v5-4180251 | kv3_hgi_v5 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (292/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc__cl254f2e73__r8b421e514-309192 | kv3_pc | 3_5_place_dp | 1.6 | last meaningful line 0.3 h ago (64/64 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-53136 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (385/385 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-4171483 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.2 h ago (379/379 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v3-680225 | kv3_pc_v3 | 3_3_place_gp | 1.4 | overflow best 0.6398 last 0.6398 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2e-1772785 | kv3_pv_v2e | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (5230/5230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v2n-1106558 | kv3_pv_v2n | tt_setup_repair | 5.1 | repair_TNS best 64359.3 last 64359.3 rows 174 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | abstract_exact | 13.0 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v1__cl9d029624-104711 | sle_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5467/5467 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 5_1_grt | 8.7 | last meaningful line 0.0 h ago (1939/1942 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | 5_2_route | 7.1 | drt_violations best 11 last 11 rows 8 | YOUNG: evidence 7.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 5_2_route | 6.7 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_2_route | 8.6 | drt_violations best 37149 last 37149 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_su_l1__cla2a78701-1772615 | slw_su_l1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5588/5588 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-1318931-26537 | 1318931 | 3_5_place_dp | 0.9 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_2_route | 9.4 | last meaningful line 0.8 h ago (272/273 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_2_route | 9.7 | drt_violations best 7748 last 7748 rows 7 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3284542 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 76863.5 last 76863.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 106210 last 106210 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.3 h ago (1280/1281 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | hold_after_tt | 7.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.5 h ago (1280/1281 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_2_route | 10.0 | last meaningful line 0.8 h ago (1286/1287 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 104735 last 104735 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.8 h ago (1280/1281 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-3797657 | kv3_hub_Wi | 3_3_place_gp | 2.6 | last meaningful line 0.2 h ago (527/527 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-208397 | kv3_pc_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (90/90 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5ne-3388791 | kv3_pv_v5ne | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (9354/9354 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t16-2139190 | serdes__t16 | 5_1_grt | 3.4 | last meaningful line 0.3 h ago (293/1301 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1373916 | slice_station__t29 | 5_2_route | 5.6 | last meaningful line 0.3 h ago (252/253 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-1002356 | slice_station__t30 | 6_report | 5.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | 5_2_route | 7.0 | last meaningful line 0.5 h ago (268/268 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t50__cl39451317-1613408 | slice_station__t50 | 5_2_route | 5.4 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t8-1450429 | slice_station__t8 | 5_2_route | 5.6 | drt_violations best 20402 last 20402 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 5.1 | last meaningful line 4.5 h ago (1421/1421 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 5_2_route | 9.4 | drt_violations best 162181 last 162181 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.1 | last meaningful line 2.1 h ago (70/123 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | 5_1_grt | 12.6 | last meaningful line 2.2 h ago (2350/3452 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3945139 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.9 | last meaningful line 0.8 h ago (70/90 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_2_route | 9.7 | drt_violations best 15 last 15 rows 10 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 5_2_route | 9.0 | drt_violations best 25486 last 25486 rows 2 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 5_1_grt | 6.4 | last meaningful line 0.3 h ago (1287/2293 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_2_route | 19.6 | drt_violations best 276145 last 276145 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 15.0 | drt_violations best 179943 last 179943 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | abstract_exact | 11.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-4091361 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 5492.67 last 5492.67 rows 234 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 13.0 | drt_violations best 154779 last 154779 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-1506383 | kit | pregrt_ff_hold | 5.9 | repair_TNS best 13549.8 last 13549.8 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-880509 | kv3_pc | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r882954158-1015979 | kv3_pc | 3_3_place_gp | 1.4 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-693721 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.6603 last 0.6603 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2045372 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.2547 last 0.2547 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v7-761647 | kv3_pv_v7 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-249432 | serdes__t13 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (294/1302 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-504053 | sle_hc0 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3906312 | sle_hc0 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5952/5953 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3587881 | slw_fw_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9985 last 0.9985 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1858609 | slw_hc2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-528594 | slw_st_b_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (1387/1387 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | acl-1637536 | acl | loop | 0.3 | repair_Violations best 37 last 82 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | acl-3727922 | acl | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | acl-3728273 | acl | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_1_grt | 14.6 | repair_Remaining best 85676 last 85676 rows 186 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-8461 | col_h9_r1__t1 | tt_setup_repair | 3.2 | repair_TNS best 9444.95 last 9444.95 rows 66 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2379110 | col_h9_r1__t1 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_2_route | 11.0 | drt_violations best 654 last 654 rows 7 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t1-856827 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.8 | last meaningful line 0.8 h ago (129/129 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1072390 | dsdv_slice_c1x_C__t10 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 0.7 h ago (137/137 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1071922 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.0 h ago (134/134 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1662949 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.8 h ago (127/127 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-829485 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-248813 | dsdv_slice_c1x_C__t7 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-469439 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1423397 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-651796 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.996 last 0.996 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-1989275 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-148282 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 12.6 | last meaningful line 0.7 h ago (302/1311 lines) | YOUNG: evidence 0.9 h < 6 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-277591 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.3 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-761061 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3782723 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 0.8 h ago (66/66 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3660443 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1046392 | kv3_pv_v3 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.5794 last 0.5794 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-425971 | kv3_pv_v4 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (7930/7930 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1555501 | kv3_pv_v4e | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6925/6925 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2251341 | ot_s81sl_leaf__t14 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t4-2368648 | ot_s81sl_leaf__t4 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2229858 | ot_s81sl_leaf__t74 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1064/1064 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | hat_gate_before_TT | 17.1 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t42__cl4bd1432c-3850024 | slice_station__t42 | postcts_gate_TT | 3.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2825399 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 3.9 | last meaningful line 2.3 h ago (45/45 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 5.2 | last meaningful line 4.8 h ago (1514/1514 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | otc-4088409-23551 | 4088409 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-4088526-25052 | 4088526 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-4108815-395 | 4108815 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t25_3 | tiles_head_r21_native_tiles_t25_3 | drt | 1.5 | last meaningful line 0.0 h ago (844/844 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | postcts_gate_FF | 6.2 | last meaningful line 0.0 h ago (46917/46917 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | tt_setup_measure | 7.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-1039289 | col_h10_r1__t1 | 3_5_place_dp | 0.8 | repair_Violations best 616677 last 616677 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | 5_1_grt | 7.0 | last meaningful line 0.0 h ago (3714/3745 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 89148.8 last 89148.8 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 78661.4 last 78661.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 6954.72 last 6954.72 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 44364 last 44364 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | pregrt_ff_hold | 7.0 | repair_TNS best 16917.6 last 16917.6 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-767926 | col_h9_r1__t1 | tt_setup_repair | 3.3 | repair_TNS best 110362 last 110362 rows 175 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 5_1_grt | 6.7 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-2822769 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hg_v1p2-1730396 | kv3_hg_v1p2 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-2580713 | kv3_pv_v3e | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (11549/11549 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | pregrt_ff_hold | 6.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| intel1 | dpkit-serdes__t12-3189529 | serdes__t12 | 3_3_place_gp | 1.1 | overflow best 0.8418 last 0.8467 rows 51 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-1261619 | serdes__t15 | 3_4_place_resized | 2.2 | last meaningful line 0.0 h ago (416/416 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (303/304 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | 5_2_route | 7.2 | drt_violations best 9238 last 9238 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | 5_2_route | 7.1 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | 5_2_route | 6.0 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 5_1_grt | 6.7 | last meaningful line 0.3 h ago (157/157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | 5_2_route | 7.1 | drt_violations best 13118 last 13118 rows 2 | YOUNG: evidence 7.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | abstract_exact | 7.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 5_2_route | 6.7 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_2_route | 12.9 | drt_violations best 6 last 6 rows 23 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_2_route | 11.8 | drt_violations best 14060 last 14060 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_2_route | 21.4 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 8.7 | last meaningful line 5.5 h ago (282/1321 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 8.7 | last meaningful line 4.2 h ago (286/1322 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_2_route | 18.3 | drt_violations best 92064 last 92064 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-69886-8249 | 69886 | signoff | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_1_grt | 6.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | acl-3517337 | acl | - | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | acl-3799862 | acl | - | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3202244 | kv3_pc_v1 | 4_1_cts | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2521135 | kv3_pc_v1 | 4_1_cts | 0.9 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2618543 | kv3_pc_v1 | 4_1_cts | 0.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 12.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_2_route | 13.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | tt_setup_repair | 1.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1020437 | col_h9_r2__t1 | 5_1_grt | 5.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | acl-1643519 | acl | - | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | acl-2549378 | acl | - | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | 5_1_grt | 7.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-1143624 | hd_lep0N_w | 5_1_grt | 3.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-1655064 | acl | - | 0.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-2168765 | acl | - | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | acl-698533 | acl | - | 0.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-col_base-2287125 | col_base | 4_1_cts | 0.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3270087 | kv3_pc_v1 | 3_3_place_gp | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4047668 | kv3_pc_v1 | 3_3_place_gp | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1340164 | kv3_pc_v1 | 3_5_place_dp | 2.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-kv3_pc_v3-288468 | kv3_pc_v3 | 3_1_place_gp_skip_io | 1.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 21.7 | repair_TNS best 81088.8 last 81088.8 rows 4 | before-window best 82811.9, window best 81088.8 | PROGRESS: repair_TNS improved 2.1 % in window |  |
| epyc10 | dpkit-kit-3547875 | kit | tt_setup_repair_grt | 5.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 5_2_route | 6.7 | drt_violations best 0 last 0 rows 11 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | 5_1_grt | 6.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 23.4 | drt_violations best 3 last 3 rows 51 | before-window best 30679, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1778326 | col_h10_r2__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-714469 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1859596 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 15.7 | drt_violations best 23091 last 23091 rows 6 | before-window best 301390, window best 23091 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair_grt | 9.3 | repair_Violations best 0 last 0 rows 48 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 9.4 | drt_violations best 3 last 3 rows 49 | before-window best 112687, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 9.4 | drt_violations best 407 last 481 rows 20 | before-window best 74638, window best 407 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 15.0 | repair_Remaining best 101605 last 101605 rows 106 | before-window best 206605, window best 101605 | PROGRESS: repair_Remaining improved 50.8 % in window |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3230537 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | pregrt_ff_hold | 6.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1561454 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | tt_setup_repair | 9.9 | repair_TNS best 0 last 0 rows 754 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_2_route | 10.1 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-439025 | serdes__t15 | 4_1_cts | 3.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 23.5 | drt_violations best 16 last 16 rows 51 | before-window best 72, window best 16 | PROGRESS: drt_violations improved 77.8 % in window |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 7.2 | last meaningful line 0.2 h ago (9316/9316 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 15.0 | drt_violations best 69438 last 69438 rows 2 | before-window best 239535, window best 69438 | PROGRESS: drt_violations improved 71.0 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 8.7 | last meaningful line 6.0 h ago (280/1319 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 8.6 | last meaningful line 5.7 h ago (282/1318 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 8.7 | last meaningful line 6.0 h ago (281/1320 lines) | PROGRESS: log still growing |  |

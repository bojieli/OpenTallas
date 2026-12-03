# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 14, 'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 156, 'NO-DATA': 12, 'EXCLUDED': 1, 'KEEP': 5, 'PROGRESS': 39}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 92066.4 last 92066.4 rows 1 | before-window best 92066.4, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 34.1 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 47.7 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 44.0 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 13.2 | last meaningful line 11.8 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 13.6 | last meaningful line 12.0 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 12.8 | last meaningful line 11.3 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 33.9 | last meaningful line 9.4 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 9.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 52.5 | last meaningful line 23.6 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 37.7 | last meaningful line 11.5 h ago (288/1347 lines) | NO-PROGRESS: no new non-iteration log line for 11.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 37.7 | last meaningful line 32.3 h ago (281/1362 lines) | NO-PROGRESS: no new non-iteration log line for 32.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 37.7 | last meaningful line 22.2 h ago (287/1368 lines) | NO-PROGRESS: no new non-iteration log line for 22.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 37.6 | last meaningful line 31.6 h ago (282/1347 lines) | NO-PROGRESS: no new non-iteration log line for 31.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 40.7 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 40.6 | last meaningful line 20.4 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 16.6 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 15.3 | grt rounds 5 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 5_1_grt | 3.1 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 44.3 | grt rounds 10 overflow 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 -> 50:2367 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 23.7 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 22.3 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 20.3 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 17.8 | last meaningful line 0.3 h ago (1285/2297 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-2006177 | col_h10_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 52670.8 last 52670.8 rows 405 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-179116 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.6 | overflow best 0.4218 last 0.4218 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-500006 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1700419 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 25279.2 last 25279.2 rows 404 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-466295 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 177 last 177 rows 18 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-839893 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.5214 last 0.5214 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3929662 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl87f3ff59-918171 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2123486 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 12016.8 last 12016.8 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 12016.8 last 12016.8 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-959670 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 11527.3 last 11527.3 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 8.0 | repair_TNS best 2.475 last 2.475 rows 11 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 6.5 | last meaningful line 2.3 h ago (318/1328 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3005439 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.6 | overflow best 0.2991 last 0.4992 rows 1368 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_2_route | 4.2 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-1106990 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-115730-27413 | 115730 | eco_route | 0.7 | last meaningful line 0.0 h ago (1294/1294 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-829169-13324 | 829169 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-830134-13734 | 830134 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_837021_ff_36333 | so_837021_ff_36333 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | so_837021_tt_36333 | so_837021_tt_36333 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | postcts_gate_TT | 24.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-2813531 | col_h9_r0_p1__t1 | 1_synth | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_2_route | 24.3 | last meaningful line 0.3 h ago (1301/1302 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-1145042 | col_h9_r0_p3__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-1235248 | col_h9_r0_p3__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-1361991 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2862361 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 62941 last 62941 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3684663 | col_h9_r2__t1 | tt_setup_repair | 1.8 | repair_TNS best 14590.7 last 14590.7 rows 109 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_2_route | 7.0 | last meaningful line 0.3 h ago (275/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_2_route | 7.2 | drt_violations best 49734 last 49734 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12-1321858 | kv3_pv_v12 | 3_3_place_gp | 0.8 | overflow best 0.483 last 0.5212 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v5e-1418270 | kv3_pv_v5e | 3_3_place_gp | 0.7 | overflow best 0.5092 last 0.5092 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | abstract_exact | 24.1 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 5_1_grt | 9.1 | last meaningful line 0.5 h ago (281/1291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | eco2-base-2312172 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-1031672-21335 | 1031672 | extract | 1.0 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1587701-27989 | 1587701 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1592511-28347 | 1592511 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2069030-10757 | 2069030 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2124310-22586 | 2124310 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2461596-15780 | 2461596 | macros_only_10 | 0.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2888695-2557 | 2888695 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2889221-21338 | 2889221 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t23_24 | tiles_head_r21_native_tiles_t23_24 | drt | 0.2 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t5_19 | tiles_head_r21_native_tiles_t5_19 | drt | 0.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1010198 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.5 h ago (70/80 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 27.0 | drt_violations best 25186 last 25186 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-3539070 | col_h9_r0_p3__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (865/865 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1143912 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.0 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 108794 last 108794 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3535011 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 16 last 37 rows 8 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-2865629 | col_h9_r2__t1 | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-3324814 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2658298 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 208190 last 208190 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2892490 | col_h9_r2__t1 | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | tt_setup_repair | 3.1 | repair_Violations best 4806 last 4806 rows 119 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | tt_setup_repair | 3.1 | repair_Violations best 5500 last 5610 rows 79 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | tt_setup_repair_grt | 14.6 | repair_Violations best 58 last 58 rows 56 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-kv3_pc_v3-1636729 | kv3_pc_v3 | 3_3_place_gp | 1.2 | overflow best 0.7607 last 0.7704 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v2n-2428239 | kv3_pv_v2n | 3_4_place_resized | 0.9 | repair_Remaining best 213451 last 213451 rows 47 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-kv3_pv_v3-180405 | kv3_pv_v3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | tt_setup_repair | 5.9 | repair_TNS best 11166.3 last 11166.3 rows 306 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-61764 | kv3_pv_v6n | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (8262/8262 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (11283/11283 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (2122/2153 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | abstract_exact | 8.4 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__cl2e5c855a-169391 | slice_station__t29 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2731/2732 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3748884 | slice_station__t29 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (2535/2535 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__cl6a190133-2297906 | slice_station__t30 | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-2791879 | slice_station__t40 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (3858/3858 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-1010585 | slice_station__t42 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1283/1539 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_2_route | 8.4 | drt_violations best 37149 last 37149 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_2_route | 8.4 | drt_violations best 1690 last 1690 rows 2 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2521983 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-106103-32243 | 106103 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-141206-28623 | 141206 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-4162365-18520 | 4162365 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-4167785-11822 | 4167785 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | otc-4187097-19373 | 4187097 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 6_report | 24.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-4101965 | col_h9_r2__t1 | 2_1_floorplan | 0.0 | repair_Viol best 2770 last 2770 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_io_cor_v1-4109351 | kv3_io_cor_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-675670 | kv3_pv_v1e | tt_setup_repair | 2.0 | repair_TNS best 14103.7 last 14103.7 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | abstract_exact | 10.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-1590704 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-2980200 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 2.6 | last meaningful line 1.3 h ago (57/57 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2732596 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1498225 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.3 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-1002037 | col_h10_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 11945.2 last 11945.2 rows 608 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_2_route | 24.3 | last meaningful line 0.2 h ago (1305/1306 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-835135 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 24096.9 last 24096.9 rows 619 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1225168 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1237208 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1192153 | col_h9_r1__t1 | pregrt_ff_hold | 2.4 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-1083820 | col_h9_r2__t1 | pregrt_ff_hold | 2.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3188601 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 12.0 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2e-3938150 | kv3_pv_v2e | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6112/6112 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t1__clb45db5be-1903491 | serdes__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 3873.76 last 3873.76 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slice_station__t28-1389829 | slice_station__t28 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (257/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.6 | last meaningful line 0.8 h ago (96/96 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-855588 | svc_hi_dsdv_svc_rs__t1_rs | 3_5_place_dp | 1.0 | last meaningful line 0.2 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3214852-8875 | 3214852 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3720486-30268 | 3720486 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1--1784191 | ap-render-dpkit-kv3_pc_v1 | dump | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-1252340 | col_h9_r0_p2__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (1280/1281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1014766 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.1998 last 0.1998 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-744279 | col_h9_r1__t1 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (191/191 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-823979 | col_h9_r1__t1 | 3_5_place_dp | 0.7 | repair_Violations best 46931 last 46931 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-1368230 | col_h9_r2__t1 | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-1865864 | kv3_hg_v1p2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p4-1899280 | kv3_hg_v1p4 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 7.1 | last meaningful line 0.1 h ago (2094/2100 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3387745 | kv3_pc_v1 | 3_5_place_dp | 4.0 | last meaningful line 1.3 h ago (78/78 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3468761 | kv3_pc_v1 | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2-3912836 | kv3_pv_v2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5150/5150 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | tt_setup_repair | 4.2 | repair_Viol best 607 last 607 rows 12 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t14-851099 | serdes__t14 | 2_1_floorplan | 0.7 | repair_Viol best 142 last 142 rows 30 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-serdes__t15__cla2127225-2234095 | serdes__t15 | 3_4_place_resized | 2.2 | last meaningful line 0.2 h ago (421/421 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_2_route | 7.7 | drt_violations best 17674 last 17674 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-425317 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1999 last 0.1999 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-576396 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1901647_ff_77022 | so_1901647_ff_77022 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_1901647_tt_77022 | so_1901647_tt_77022 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1440918 | col_h10_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3559 last 3559 rows 1098 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | tt_setup_repair | 4.8 | repair_TNS best 45844.8 last 45844.8 rows 465 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4109848 | col_h10_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line -0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-2399369 | col_h10_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1401407 | col_h9_r0_p1__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6857/6857 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2157157 | col_h9_r0_p5__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvf71da13a-2138699 | col_h9_r0_p5__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1636119 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 1027 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair_grt | 7.6 | repair_Viol best 356 last 356 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_hub_Wi-3695767 | kv3_hub_Wi | 2_1_floorplan | 1.2 | repair_Viol best 3382 last 3382 rows 192 | YOUNG: stage 1.0 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 3_5_place_dp | 4.5 | last meaningful line 1.8 h ago (67/67 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_2_route | 19.3 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | 5_2_route | 10.4 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1566110 | slice_station__t44 | tt_setup_repair_grt | 1.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t7__cl362204c4-1900219 | slice_station__t7 | hat_gate_before_FF | 0.8 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 36.2 | last meaningful line 0.8 h ago (297/298 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t2-1226049 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3-1184006 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1543812 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.7 | last meaningful line 0.3 h ago (83/83 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t3-912764 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 1.8 | repair_Viol best 4035 last 4035 rows 1376 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-907765 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.8 | last meaningful line 0.1 h ago (1515/1515 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | otc-1088456-2225 | 1088456 | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | otc-1094884-24340 | 1094884 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-909328 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 180642 last 180642 rows 43 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_TNS best 23737.3 last 23737.3 rows 72 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-809572 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 169676 last 169676 rows 68 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4-4080296 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 2.4 | last meaningful line 1.0 h ago (69/69 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-4079504 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.4 | last meaningful line 0.8 h ago (70/70 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-4088185 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.4 | overflow best 0.1988 last 0.1988 rows 96 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-2054642 | hd_lep0N | 3_3_place_gp | 0.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | otc-2061815-2229 | 2061815 | extract | 0.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 30.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | tt_setup_repair | 1.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-2983847 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 50.7 | repair_TNS best 15716.4 last 15716.4 rows 90 | before-window best 16702.2, window best 15716.4 | PROGRESS: repair_TNS improved 5.9 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 18.0 | drt_violations best 6321 last 6321 rows 14 | before-window best 58199, window best 6321 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | tt_setup_repair | 2.7 | repair_TNS best 0 last 0 rows 503 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t4-75012 | serdes__t4 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 24.2 | drt_violations best 480 last 2956 rows 42 | before-window best 523, window best 480 | PROGRESS: drt_violations improved 8.2 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 13.0 | drt_violations best 4444 last 4444 rows 14 | before-window best 105140, window best 4444 | PROGRESS: drt_violations improved 95.8 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 23.3 | drt_violations best 3 last 3 rows 51 | before-window best 10, window best 3 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2853726 | col_h10_r1__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-4090029 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 15.2 | drt_violations best 12674 last 12674 rows 6 | before-window best 177978, window best 12674 | PROGRESS: drt_violations improved 92.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-4098698 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2645271 | col_h9_r1__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2672365 | col_h9_r2__t1 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-2879524 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 19.7 | drt_violations best 144140 last 144140 rows 3 | before-window best 328017, window best 144140 | PROGRESS: drt_violations improved 56.1 % in window |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 14.4 | drt_violations best 5 last 5 rows 42 | before-window best 10847, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-serdes__t12-3558666 | serdes__t12 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 23.9 | drt_violations best 3 last 3 rows 51 | before-window best 29, window best 3 | PROGRESS: drt_violations improved 89.7 % in window |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 14.8 | drt_violations best 19719 last 19719 rows 2 | before-window best 155620, window best 19719 | PROGRESS: drt_violations improved 87.3 % in window |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3119829 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-379515 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-771441 | col_h9_r1__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 43.4 | drt_violations best 15663 last 15663 rows 11 | before-window best 34449, window best 15663 | PROGRESS: drt_violations improved 54.5 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-833363 | col_h9_r2__t1 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-947855 | kv3_hgi_v1 | pregrt_ff_hold | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 14.8 | drt_violations best 7595 last 7595 rows 14 | before-window best 191206, window best 7595 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1174182 | ot_s81sl_leaf__t55 | tt_setup_repair_grt | 0.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_2_route | 6.9 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-867034 | col_h9_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 23.2 | drt_violations best 3575 last 3575 rows 15 | before-window best 6780, window best 3575 | PROGRESS: drt_violations improved 47.3 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1335907 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-2914438 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 27.4 | drt_violations best 298437 last 298437 rows 2 | before-window best 593441, window best 298437 | PROGRESS: drt_violations improved 49.7 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 37.7 | drt_violations best 4307 last 17043 rows 18 | before-window best 4769, window best 4307 | PROGRESS: drt_violations improved 9.7 % in window |  |

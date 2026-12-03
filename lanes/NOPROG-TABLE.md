# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 03:46 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 24, 'UNSIGNABLE': 1, 'GRT-LABEL': 12, 'YOUNG': 187, 'NO-DATA': 4, 'KEEP': 6, 'PROGRESS': 46}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | pregrt_ff_hold | 9.2 | repair_TNS best 128253 last 128253 rows 1 | before-window best 128253, window best 128253 | NO-PROGRESS: repair_TNS best 128253 vs 128253 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 14.7 | last meaningful line 10.0 h ago (285/1328 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | pregrt_ff_hold | 6.3 | repair_TNS best 51781.6 last 51781.6 rows 1 | before-window best 51781.6, window best 51781.6 | NO-PROGRESS: repair_TNS best 51781.6 vs 51781.6 before window: < 2 % in 2 h | CANCELLED |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 86867.4 last 86867.4 rows 1 | before-window best 86867.4, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 31.6 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 45.2 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 41.5 | drt_violations best 5 last 5 rows 42 | before-window best 5, window best 5 | NO-PROGRESS: drt_violations best 5 vs 5 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 8.4 | last meaningful line 6.0 h ago (85/85 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 10.7 | last meaningful line 9.3 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 11.1 | last meaningful line 9.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 10.3 | last meaningful line 8.8 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.5 | overflow best 0.2983 last 0.4824 rows 2304 | before-window best 0.2983, window best 0.4362 | NO-PROGRESS: overflow best 0.4362 vs 0.2983 before window: < 2 % in 6 h | CANCELLED |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 31.7 | last meaningful line 7.1 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 7.1 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-400537 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 12016.8 last 12016.8 rows 1 | before-window best 12016.8, window best 12016.8 | NO-PROGRESS: repair_TNS best 12016.8 vs 12016.8 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 213821 last 213821 rows 1 | before-window best 213821, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 50.0 | last meaningful line 23.3 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 247487 last 247487 rows 1 | before-window best 247487, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 263529 last 263529 rows 1 | before-window best 263529, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | CANCELLED |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 35.2 | last meaningful line 9.0 h ago (288/1341 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 35.2 | last meaningful line 30.3 h ago (281/1360 lines) | NO-PROGRESS: no new non-iteration log line for 30.3 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 35.2 | last meaningful line 19.8 h ago (287/1367 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 35.1 | last meaningful line 29.6 h ago (282/1345 lines) | NO-PROGRESS: no new non-iteration log line for 29.6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 38.2 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 38.1 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 14.1 | grt rounds 2 overflow 5:63495 -> 10:43361 | GRT-LABEL: DESIGN-FAIL: overflow 43361 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 25.7 | grt rounds 2 overflow 5:14064 -> 10:11756 | GRT-LABEL: DESIGN-FAIL: overflow 11756 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 21.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 12.8 | grt rounds 4 overflow 5:109062 -> 10:8010 -> 15:6250 -> 20:5918 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 12.1 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 41.8 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 21.2 | grt rounds 2 overflow 5:38083 -> 10:38036 | GRT-LABEL: DESIGN-FAIL: overflow 38036 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 19.8 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 24.6 | grt rounds 2 overflow 5:70030 -> 10:67668 | GRT-LABEL: DESIGN-FAIL: overflow 67668 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 17.8 | grt rounds 2 overflow 5:56353 -> 10:34684 | GRT-LABEL: DESIGN-FAIL: overflow 34684 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 16.8 | grt rounds 2 overflow 5:61720 -> 10:47203 | GRT-LABEL: DESIGN-FAIL: overflow 47203 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-3977076 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 12829.6 last 12829.6 rows 384 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | tt_setup_measure | 4.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 5666.71 last 5666.71 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 19582.3 last 19582.3 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv8995e794-1982231 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 20926.8 last 20926.8 rows 238 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-2014260 | col_h9_r0_p5__t1 | tt_setup_repair | 2.9 | repair_TNS best 16.17 last 16.17 rows 287 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 170803 last 170803 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (2308/2308 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3472259 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 11302.1 last 11302.1 rows 274 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2845010 | col_h9_r2__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3344736 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 177514 last 177514 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 156 last 205 rows 28 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 5.5 | repair_TNS best 5159.46 last 5159.46 rows 3 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3614102 | kv3_pc_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4-1189914 | kv3_pv_v4 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 14.2 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3005439 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.1 | overflow best 0.2996 last 0.5001 rows 546 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-3414621 | slice_station__t25 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (1297/1704 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | 5_2_route | 6.6 | drt_violations best 139 last 139 rows 4 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | 5_2_route | 6.3 | drt_violations best 18140 last 18140 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | abstract_exact | 49.8 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | hat_gate_before_FF | 5.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | hat_gate_before_TT | 5.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | 5_1_grt | 22.4 | last meaningful line 2.3 h ago (1289/2328 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 287452 last 287452 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | postcts_gate_FF | 22.0 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 18391.4 last 18391.4 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 88275.5 last 88275.5 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 78016.4 last 78016.4 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 242536 last 242536 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3708754 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 46217.4 last 46217.4 rows 62 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (2319/3379 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_2_route | 9.0 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (3457/3489 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | tt_setup_repair_grt | 5.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | postcts_gate_FF | 16.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (300/1307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | postcts_gate_TT | 4.9 | last meaningful line -0.0 h ago (28400/28400 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | postcts_gate_TT | 21.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 10.8 | drt_violations best 5543 last 5543 rows 11 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t3-3508674 | serdes__t3 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t4-2862739 | serdes__t4 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | 5_2_route | 5.6 | drt_violations best 19866 last 19866 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1592210 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.7 | last meaningful line 0.8 h ago (85/85 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p4__t1__pv07945c1e-3245025 | col_h10_r0_p4__t1 | tt_setup_repair | 2.3 | repair_TNS best 7977.37 last 7977.37 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | 5_2_route | 24.5 | drt_violations best 160544 last 160544 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-315699 | col_h10_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.1 h ago (1281/1282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.2 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-49315 | col_h9_r0_p3__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6216/6216 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-520430 | col_h9_r0_p3__t1 | tt_setup_repair | 3.4 | repair_TNS best 10693.3 last 10693.3 rows 160 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-758944 | col_h9_r0_p4__t1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-534707 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 43234.2 last 43234.2 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-559741 | col_h9_r0_p5__t1 | tt_setup_repair | 3.4 | repair_TNS best 3430.46 last 3430.46 rows 360 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvee6f8140-1207167 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1115/1115 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-11421 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (72/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-866011 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-392561 | col_h9_r1__t1 | tt_setup_repair | 3.5 | repair_TNS best 7079.61 last 7079.61 rows 275 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 12.7 | drt_violations best 51764 last 51764 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-694455 | col_h9_r1__t1 | tt_setup_repair | 3.4 | repair_Violations best 261 last 261 rows 17 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-417389 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-944462 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 108625 last 108625 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-413426 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-951937 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (1155/1155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p3__r838481cd7-873146 | kv3_hg_v1p3__r838481cd7 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6755/6756 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (8100/8101 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 17.2 | drt_violations best 170537 last 170537 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v7-998573 | kv3_hgi_v7 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6479/6480 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-3178137 | kv3_pc_v1 | 3_5_place_dp | 2.3 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (9556/9556 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v6n-61764 | kv3_pv_v6n | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v7e-3962801 | kv3_pv_v7e | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t16-3265053 | serdes__t16 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_2_route | 5.9 | drt_violations best 19619 last 19619 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_2_route | 5.9 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | 5_2_route | 5.9 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | otc-1404739-8979 | 1404739 | signoff | 1.2 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | otc-2231323-26168 | 2231323 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_2370895_ff_20801 | so_2370895_ff_20801 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_2370895_tt_20801 | so_2370895_tt_20801 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 21.3 | drt_violations best 124294 last 124294 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | abstract_exact | 23.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-2798290 | col_h9_r2__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 12.3 | drt_violations best 155620 last 155620 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_2_route | 7.9 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-2980200 | svc_hi_dsdv_svc_rs__t2 | 1_synth | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 5.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 106183 last 106183 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 14040.2 last 14040.2 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | postcts_gate_FF | 21.8 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3854995 | col_h9_r0_p2__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (7466/7466 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 13486.6 last 13486.6 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3848288 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-293311 | col_h9_r0_p3__t1 | tt_setup_repair | 3.1 | repair_TNS best 1278.76 last 1278.76 rows 227 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 28160.7 last 28160.7 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-4156451 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8385 last 0.8385 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 55289.6 last 55289.6 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-1340825 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 42957.4 last 42957.4 rows 632 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3388959 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 78858.6 last 78858.6 rows 159 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-784237 | col_h9_r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1022488 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-516771 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5021/5021 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-710483 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-52288 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5241/5241 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (3540/3546 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (2316/2395 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (2927/2933 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | 5_2_route | 9.9 | drt_violations best 144690 last 144690 rows 2 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3745394 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.4 | overflow best 0.2966 last 0.5944 rows 541 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3704568 | ot_s81sl_leaf__t6 | 3_3_place_gp | 3.4 | overflow best 0.2968 last 0.4118 rows 568 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1832427 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.8791 last 0.8791 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-3629723 | svc_hi_dsdv_svc_rs__t2 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1654668 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2211991 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 1.0 | repair_Viol best 4112 last 4112 rows 776 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2154597 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.0 | repair_Viol best 4033 last 4033 rows 1059 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-773160-22275 | 773160 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2885353_ff_49258 | so_2885353_ff_49258 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc8 | so_2885353_tt_49258 | so_2885353_tt_49258 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-1239871 | col_h10_r1__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3678335 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.6 | last meaningful line 0.3 h ago (72/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3712269 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2753939 | col_h9_r0_p3__t1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (1152/1152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 100685 last 100685 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-3749611 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.5 | last meaningful line 0.1 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3253576 | col_h9_r1__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 102895 last 102895 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-851635 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (2317/2466 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.3 h ago (2315/3349 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1195519 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.3958 last 0.3958 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 6_report | 13.5 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3387745 | kv3_pc_v1 | 3_3_place_gp | 1.8 | overflow best 0.8147 last 0.8147 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1423816 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-3283433 | kv3_pv_v3 | 3_3_place_gp | 1.9 | overflow best 0.4237 last 0.4237 rows 20 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3184690 | kv3_pv_v4e | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7595/7595 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-3385996 | kv3_pv_v6e | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pve-799458 | kv3_pve | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 13.5 | drt_violations best 145190 last 145190 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-1091660 | serdes__t12 | 1_2_yosys | 0.6 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t2-2648167 | serdes__t2 | 3_3_place_gp | 2.4 | overflow best 0.1913 last 0.1997 rows 118 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | postcts_gate_FF | 4.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | postcts_gate_FF | 5.4 | last meaningful line 0.0 h ago (906/906 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-3834196 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 1.0 h ago (70/88 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-967542 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.5 | last meaningful line 1.3 h ago (72/84 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2154120 | col_h9_r0_p5__t1 | tt_setup_repair | 3.9 | repair_TNS best 68570.6 last 68570.6 rows 90 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | tt_setup_repair | 4.0 | repair_TNS best 2503.5 last 2503.5 rows 162 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-1105872 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.4 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | tt_setup_repair | 4.1 | repair_TNS best 20335.3 last 20335.3 rows 85 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3772798 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 61108 last 61108 rows 203 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-3828315 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 93433.8 last 93433.8 rows 121 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | tt_setup_repair | 4.1 | repair_TNS best 53714.4 last 53714.4 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-3940874 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 161870 last 161870 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3691040 | col_h9_r2__t1 | tt_setup_repair | 2.4 | repair_TNS best 6243.48 last 6243.48 rows 150 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1879318 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-3839941 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 62626.8 last 62626.8 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 3_3_place_gp | 4.5 | overflow best 0.1506 last 0.1506 rows 45 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-153879 | kv3_pc_v1 | 3_3_place_gp | 2.0 | overflow best 0.2072 last 0.2072 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3531835 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | abstract_exact | 22.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | postcts_gate_TT | 7.9 | last meaningful line 0.2 h ago (788/788 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t21-3753629 | slice_station__t21 | 5_2_route | 2.4 | drt_violations best 9046 last 9046 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-slice_station__t30__cl6a190133-2892995 | slice_station__t30 | 3_3_place_gp | 0.2 | overflow best 0.2371 last 0.2387 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t40__cl1ea9de02-2853058 | slice_station__t40 | 3_3_place_gp | 0.3 | overflow best 0.2396 last 0.2396 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t42__cl4bd1432c-2801117 | slice_station__t42 | 3_3_place_gp | 0.3 | overflow best 0.2014 last 0.2019 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t7__cl362204c4-2963384 | slice_station__t7 | 3_3_place_gp | 0.2 | overflow best 0.2356 last 0.2356 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 5_2_route | 33.7 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1976422 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-3518991 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.3517 last 0.3517 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2707875 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (71/81 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2708382 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 73302.5 last 73302.5 rows 72 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1200/1200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | hat_gate_before_FF | 6.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | 5_2_route | 5.9 | last meaningful line 0.0 h ago (1276/1277 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 20.4 | last meaningful line 1.0 h ago (318/1325 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 28.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-686590 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | 5_1_grt | 6.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-960170 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2819888 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | 5_2_route | 6.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 15.3 | repair_Remaining best 103885 last 103885 rows 108 | before-window best 210885, window best 103885 | PROGRESS: repair_Remaining improved 50.7 % in window |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2943905 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2877654 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 48.2 | repair_TNS best 17653.1 last 17653.1 rows 79 | before-window best 18265.2, window best 17653.1 | PROGRESS: repair_TNS improved 3.4 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-726349 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3978831 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-726936 | col_h9_r1__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 15.5 | drt_violations best 13095 last 13095 rows 9 | before-window best 189239, window best 13095 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-805643 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-705704 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-781830 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | 5_1_grt | 4.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1157907 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-735550 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_Violations best 1362 last 1364 rows 77 | before-window best 341976, window best 1362 | PROGRESS: repair_Violations improved 99.6 % in window |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | tt_setup_repair_grt | 4.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | 5_1_grt | 4.7 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-1757061 | col_h9_r1__t1 | 3_5_place_dp | 0.5 | repair_Violations best 0 last 0 rows 22 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | 5_1_grt | 5.8 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 25.2 | last meaningful line 2.3 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 21.9 | drt_violations best 480 last 750 rows 38 | before-window best 820, window best 480 | PROGRESS: drt_violations improved 41.5 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 21.9 | drt_violations best 76 last 76 rows 56 | before-window best 116, window best 76 | PROGRESS: drt_violations improved 34.5 % in window |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | 3_5_place_dp | 6.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 21.1 | drt_violations best 3 last 3 rows 51 | before-window best 56, window best 3 | PROGRESS: drt_violations improved 94.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-733991 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-23327 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 11.9 | drt_violations best 27 last 32 rows 19 | before-window best 239535, window best 27 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 42.2 | drt_violations best 1377 last 2517 rows 29 | before-window best 1377, window best 2517 | PROGRESS: drt_violations: falling inside the active iteration (2517 -> 2362) |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 22.2 | drt_violations best 1420 last 1420 rows 10 | before-window best 164122, window best 1420 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 21.4 | drt_violations best 3 last 3 rows 46 | before-window best 10853, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-250234 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-serdes__t2-3571862 | serdes__t2 | tt_setup_repair | 1.8 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 41.1 | drt_violations best 21876 last 21876 rows 9 | before-window best 131226, window best 21876 | PROGRESS: drt_violations improved 83.3 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 5_2_route | 9.4 | drt_violations best 0 last 0 rows 16 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 12.6 | drt_violations best 10638 last 10638 rows 11 | before-window best 191206, window best 10638 | PROGRESS: drt_violations improved 94.4 % in window |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 24.0 | drt_violations best 1 last 1 rows 48 | before-window best 1788, window best 1 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 20.7 | drt_violations best 4704 last 4704 rows 14 | before-window best 13302, window best 4704 | PROGRESS: drt_violations improved 64.6 % in window |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 24.9 | drt_violations best 593441 last 593441 rows 1 | before-window best 593441, window best 593441 | PROGRESS: drt_violations: active iteration at 479620 < best completed total 593441 (in-ite |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 35.2 | drt_violations best 4560 last 4560 rows 16 | before-window best 5076, window best 4560 | PROGRESS: drt_violations improved 10.2 % in window |  |

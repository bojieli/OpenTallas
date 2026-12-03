# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 16, 'UNSIGNABLE': 2, 'GRT-LABEL': 16, 'YOUNG': 197, 'NO-DATA': 2, 'KEEP': 5, 'PROGRESS': 39}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1248380 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 120931 last 120931 rows 1 | before-window best 120931, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-serdes__t15__cla3d02796-1200350 | serdes__t15 | 5_1_grt | 11.5 | last meaningful line 6.8 h ago (285/1322 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2895404 | col_h10_r1__t1 | pregrt_ff_hold | 7.6 | repair_TNS best 59221.3 last 59221.3 rows 1 | before-window best 59221.3, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-3039031 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 176448 last 176448 rows 1 | before-window best 176448, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3045824 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 168182 last 168182 rows 1 | before-window best 168182, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-2937728 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | drt | 28.4 | last meaningful line 20.0 h ago (1421/1421 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 42.2 | grt rounds 8 overflow 15:8129 -> 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 | UNSIGNABLE: GRT overflow flat: overflow 4047 at iteration 35 -> 4454 at iteration 40: flat f | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-217515 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 7.7 | last meaningful line 6.3 h ago (70/70 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-3423524 | svc_hi_dsdv_svc_rs__t4 | 3_5_place_dp | 8.1 | last meaningful line 6.5 h ago (69/69 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3363262 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 8.1 | last meaningful line 6.3 h ago (84/84 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S10-SVC decides; never  |
| epyc9 | dpkit-kv_acl-578236 | kv_acl | 5_1_grt | 24.3 | grt rounds 2 overflow 5:42449 -> 10:43191 | UNSIGNABLE: GRT overflow flat: overflow 42449 at iteration 5 -> 43191 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 47.0 | last meaningful line 23.0 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 23.0 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 32.2 | last meaningful line 27.9 h ago (281/1358 lines) | NO-PROGRESS: no new non-iteration log line for 27.9 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 5_1_grt | 32.2 | last meaningful line 16.8 h ago (287/1363 lines) | NO-PROGRESS: no new non-iteration log line for 16.8 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 32.1 | last meaningful line 27.2 h ago (282/1342 lines) | NO-PROGRESS: no new non-iteration log line for 27.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 35.2 | last meaningful line 20.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 35.1 | last meaningful line 20.2 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-coll_core-2391529 | coll_core | 5_1_grt | 13.9 | grt rounds 2 overflow 5:11892 -> 10:7747 | GRT-LABEL: DESIGN-FAIL: overflow 7747 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-4189682 | kv3_hgi_v2 | 5_1_grt | 1.7 | grt rounds 2 overflow 5:21126 -> 10:15333 | GRT-LABEL: DESIGN-FAIL: overflow 15333 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v2ne-444187 | kv3_pv_v2ne | 5_1_grt | 18.0 | grt rounds 2 overflow 5:48312 -> 10:38653 | GRT-LABEL: DESIGN-FAIL: overflow 38653 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v5e-100028 | kv3_pv_v5e | 5_1_grt | 18.3 | grt rounds 2 overflow 5:144889 -> 10:106523 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v5n-517696 | kv3_pv_v5n | 5_1_grt | 18.0 | grt rounds 2 overflow 5:73582 -> 10:59929 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 9.5 | grt rounds 3 overflow 5:109062 -> 10:8010 -> 15:6250 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-475768 | kv3_hgi_v6 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 38.6 | grt rounds 9 overflow 20:8070 -> 25:6642 -> 30:3444 -> 35:2699 -> 40:2867 -> 45:2466 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-kv3_pv_v1-325025 | kv3_pv_v1 | 5_1_grt | 18.0 | grt rounds 2 overflow 5:43417 -> 10:37524 | GRT-LABEL: DESIGN-FAIL: overflow 37524 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg-813878 | kv3_hg | 5_1_grt | 16.8 | grt rounds 2 overflow 5:53021 -> 10:42659 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-4005650 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 19.0 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1696800 | kv3_hgi_v1 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:43968 -> 10:41398 | GRT-LABEL: DESIGN-FAIL: overflow 41398 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v3-2016028 | kv3_pv_v3 | 5_1_grt | 21.6 | grt rounds 2 overflow 5:70030 -> 10:67668 | GRT-LABEL: DESIGN-FAIL: overflow 67668 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pv_v4-3301923 | kv3_pv_v4 | 5_1_grt | 18.5 | grt rounds 2 overflow 5:35857 -> 10:36256 | GRT-LABEL: DESIGN-FAIL: overflow 36256 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6ne-2905601 | kv3_pv_v6ne | 5_1_grt | 13.8 | grt rounds 2 overflow 5:61720 -> 10:47203 | GRT-LABEL: DESIGN-FAIL: overflow 47203 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-3101758 | kv3_hgi_v8 | 5_1_grt | 17.4 | grt rounds 2 overflow 5:60042 -> 10:41898 | GRT-LABEL: DESIGN-FAIL: overflow 41898 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-315955 | col_h10_r1__t1 | 5_1_grt | 12.1 | last meaningful line 4.0 h ago (1285/2319 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-2421791 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.6 | last meaningful line 1.5 h ago (70/108 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-76396 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.2 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-428657 | col_h9_r0_p1__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-215154 | col_h9_r0_p2__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7097/7097 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-527330 | col_h9_r0_p3__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-228911 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1176114 | col_h9_r0_p5__t1 | 5_1_grt | 11.5 | last meaningful line 0.4 h ago (2363/3477 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvf71da13a-276014 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7182/7182 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1139652 | col_h9_r0_p6__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 109304 last 109304 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2420869 | col_h9_r1__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4096960 | col_h9_r1__t1 | 5_2_route | 12.3 | drt_violations best 58199 last 58199 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-261825 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 53166 last 53166 rows 163 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-66188 | col_h9_r2__t1 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (1151/1151 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-304921 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 23846.5 last 23846.5 rows 175 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-3678695 | col_h9_r2__t1 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (1278/1279 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2893838 | col_h9_r2__t1 | tt_setup_repair | 2.2 | repair_TNS best 2238.24 last 2238.24 rows 62 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_LP__t2-2895204 | dsdv_slice_lepe_mu_LP__t2 | pregrt_ff_hold | 2.2 | repair_TNS best 2803.82 last 2803.82 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-2033605 | hd_lep0N_w | 5_2_route | 4.7 | last meaningful line 0.1 h ago (264/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-585628 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6918/6918 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p5-166643 | kv3_hg_v1p5 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_io_cor_v1-556868 | kv3_io_cor_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (4689/4689 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573320 | kv3_pc_v1 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1e-520139 | kv3_pv_v1e | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2045778 | kv3_pv_v5ne | 5_1_grt | 10.9 | last meaningful line 1.8 h ago (283/1292 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2011357 | kv3_pv_v8e | tt_setup_repair_grt | 10.9 | repair_Violations best 46 last 60 rows 91 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-229785 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.8 | overflow best 0.2828 last 0.2828 rows 916 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-44332 | serdes__t12 | tt_setup_repair | 1.2 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t1__clb45db5be-3797216 | serdes__t1 | tt_setup_repair | 1.6 | repair_Viol best 77 last 77 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-1654677 | sle_ctl | hat_gate_before_TT | 13.7 | last meaningful line 0.5 h ago (45/45 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1213267 | slice_station__t38 | postcts_gate_TT | 3.3 | last meaningful line 0.1 h ago (44350/44350 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cl39451317-1698191 | slice_station__t50 | hat_gate_after_TT | 3.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-547734 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (72/81 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-549979 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.5 h ago (70/82 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-924979 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (70/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3835901 | col_h10_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 66587.6 last 66587.6 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-4191755 | col_h10_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 62178 last 62178 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-549994 | col_h10_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 18214.3 last 18214.3 rows 335 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl8b686b3e-3654981 | col_h10_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 59179.8 last 59179.8 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-82252 | col_h10_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 133988 last 133988 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1976070 | col_h9_r0_p1__t1 | hat_gate_before_FF | 19.4 | last meaningful line 0.3 h ago (38/38 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-553621 | col_h9_r0_p1__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7143/7143 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2864163 | col_h9_r0_p2__t1 | 5_1_grt | 19.0 | last meaningful line 1.8 h ago (1288/2309 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1855806 | col_h9_r0_p2__t1 | 5_2_route | 19.5 | drt_violations best 121920 last 121920 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-647573 | col_h9_r0_p3__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7293/7293 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-706766 | col_h9_r0_p3__t1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (6945/6945 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-818837 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (72/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pvc1b82625-647303 | col_h9_r0_p5__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7286/7286 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-1316698 | col_h9_r1__t1 | hold_gate | 3.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1107180 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 37013.9 last 37013.9 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-230055 | col_h9_r2__t1 | 5_1_grt | 6.0 | last meaningful line 0.3 h ago (3478/3510 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-2373318 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 14501.2 last 14501.2 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-4077328 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3765839 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-kv3_io_cor-3913409 | kv3_io_cor | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (1696/1728 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-1546538 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1927706 | kv3_pc_v1 | 3_5_place_dp | 3.0 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-789071 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v2-860280 | kv3_pv_v2 | 5_1_grt | 22.7 | last meaningful line 0.5 h ago (283/1292 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc13 | dpkit-kv_base-1591568 | kv_base | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-2261745 | ot_s81sl_leaf__t68 | 5_2_route | 7.8 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2171615 | ot_s81sl_leaf__t72 | 5_1_grt | 7.8 | last meaningful line 1.7 h ago (289/1298 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t22-2699946 | slice_station__t22 | hat_gate_after_TT | 2.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1592210 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t18_5 | tiles_head_r21_native_tiles_t18_5 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t20_10 | tiles_head_r21_native_tiles_t20_10 | drt | 0.1 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2412301 | col_h10_r1__t1 | postcts_gate_FF | 21.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-2854006 | col_h10_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 34417.6 last 34417.6 rows 64 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-520430 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-534707 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvbca8d846-559741 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-866011 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2427730 | col_h9_r1__t1 | 5_2_route | 9.5 | last meaningful line 0.3 h ago (1288/1289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-694455 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2854595 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 16566.2 last 16566.2 rows 26 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2866205 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 20175.5 last 20175.5 rows 12 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl87f3ff59-2860547 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 66271.8 last 66271.8 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-944462 | col_h9_r2__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-413426 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 14 last 37 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-951937 | col_h9_r2__t1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-3064684 | col_h9_r2__t1 | 5_2_route | 10.8 | drt_violations best 133 last 161 rows 22 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-705916 | col_h9_r2__t1 | 5_2_route | 9.8 | drt_violations best 62941 last 62941 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-1633411 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-1996503 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-kv3_hgi_v1__cl141fc26e-669045 | kv3_hgi_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3542/3542 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v3-1528628 | kv3_hgi_v3 | 5_2_route | 14.0 | last meaningful line 0.3 h ago (302/303 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-827175 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 1.3 h ago (66/66 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v3n-671435 | kv3_pv_v3n | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8-143007 | kv3_pv_v8 | 5_2_route | 15.9 | drt_violations best 378080 last 378080 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-4105204 | sle_st_b_v1 | 6_report | 14.9 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cl66b71008-3244659 | slice_station__t24 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (259/260 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3121180 | slice_station__t24 | 5_2_route | 2.7 | drt_violations best 7844 last 7844 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t27-3146436 | slice_station__t27 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-3137237 | slice_station__t43 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (269/1276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t49-3307646 | slice_station__t49 | hat_gate_before_FF | 2.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-2277264 | slice_station__t6 | 5_2_route | 3.0 | last meaningful line 0.1 h ago (258/258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t8-2146983 | slice_station__t8 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (269/270 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | so_963755_ff_52939 | so_963755_ff_52939 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_963755_tt_52939 | so_963755_tt_52939 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3414344 | col_h9_r0_p2__t1 | 5_2_route | 18.9 | drt_violations best 164122 last 164122 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-220561 | col_h9_r0_p2__t1 | 5_2_route | 18.0 | last meaningful line 0.5 h ago (1295/1296 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2071424 | col_h9_r0_p2__t1 | 5_2_route | 20.2 | drt_violations best 121498 last 121498 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-2843209 | col_h9_r2__t1 | 5_2_route | 8.9 | drt_violations best 103149 last 103149 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t13-2494580 | serdes__t13 | 5_2_route | 9.0 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-1718392 | slw_hc2 | postcts_gate_TT | 16.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3721067 | slw_hc3 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (985/991 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1514807-30588 | 1514807 | signoff | 1.1 | last meaningful line 1.1 h ago (2/2 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3248922 | cbf_q00_s2 | 5_2_route | 17.5 | last meaningful line 0.7 h ago (294/295 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-1265896 | col_h10_r0_p1__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (9472/9472 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-1770141 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 1.0 h ago (72/88 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2849198 | col_h10_r0_p4__t1 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-684393 | col_h10_r1__t1 | generate_abstract | 26.6 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-614508 | col_h9_r0_p1__t1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6891/6891 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-262771 | col_h9_r0_p1__t1 | 5_1_grt | 18.8 | last meaningful line 1.7 h ago (1292/2333 lines) | YOUNG: evidence 2.2 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-250234 | col_h9_r0_p2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2222048 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.8 h ago (72/83 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-293311 | col_h9_r0_p3__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc93af856-961007 | col_h9_r0_p5__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7472/7472 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1181800 | col_h9_r0_p5__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (7225/7225 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-244647 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 140941 last 140941 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-201407 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 178724 last 178724 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-3734712 | col_h9_r1__t1 | tt_setup_repair | 1.8 | repair_TNS best 53616.6 last 53616.6 rows 223 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-4161898 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | last meaningful line -0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2375807 | col_h9_r1__t1 | tt_setup_repair | 2.3 | repair_TNS best 54080.2 last 54080.2 rows 517 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4015090 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.3693 last 0.3726 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-1329830 | col_h9_r2__t1 | tt_setup_repair | 1.1 | repair_TNS best 36859 last 36859 rows 132 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3905112 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2380261 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-372932 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 13727.2 last 13727.2 rows 64 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-2873171 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 6.5 | last meaningful line 0.4 h ago (1325/2777 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2569969 | kv3_hg_v1p6 | 3_3_place_gp | 0.7 | overflow best 0.4052 last 0.4052 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi-2069734 | kv3_hgi | postcts_gate_TT | 6.9 | last meaningful line 0.2 h ago (44/44 lines) | YOUNG: evidence 6.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4037273 | kv3_pc_v1 | 3_5_place_dp | 3.2 | last meaningful line 1.0 h ago (66/66 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v2-480110 | kv3_pv_v2 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_sys_SD-1666582 | kv3_sys_SD | abstract_exact | 2.6 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3745394 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3704568 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t20-1056798 | slice_station__t20 | postcts_gate_FF | 1.2 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t23-453866 | slice_station__t23 | 5_2_route | 1.5 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2515743 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.1 | overflow best 0.2983 last 0.4786 rows 1268 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-1545837 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.4 | last meaningful line 3.0 h ago (85/85 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1192050 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.3 | last meaningful line 5.8 h ago (70/70 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | otc-1674578-15086 | 1674578 | signoff | 1.0 | last meaningful line 0.9 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-3277188 | col_h10_r0_p1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 92237.7 last 92237.7 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1070339 | col_h10_r1__t1 | 3_2_place_iop | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2495202 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.2 | last meaningful line 0.8 h ago (72/89 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3979769 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (71/95 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2797197 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 118504 last 118504 rows 184 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1678882 | col_h9_r1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3534535 | col_h9_r2__t1 | 5_2_route | 6.4 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-2424244 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-3351293 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3665319 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 31612.1 last 31612.1 rows 196 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2542845 | col_h9_r2__t1 | 5_2_route | 13.3 | drt_violations best 353 last 353 rows 15 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1809694 | col_h9_r2__t1 | 5_2_route | 10.5 | drt_violations best 631 last 631 rows 5 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-621629 | col_h9_r2__t1 | 5_2_route | 8.6 | last meaningful line 0.1 h ago (1292/1293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1778379 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 10.5 | drt_violations best 4 last 4 rows 49 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8822/8822 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1323623 | kv3_pc_v1 | 3_5_place_dp | 2.9 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1423816 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (542/542 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2926252 | kv3_pv_v1n | 3_3_place_gp | 1.9 | overflow best 0.2008 last 0.2008 rows 35 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 9.6 | drt_violations best 191206 last 191206 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t55-1896440 | ot_s81sl_leaf__t55 | 5_2_route | 10.5 | last meaningful line 0.4 h ago (288/289 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-2226152 | slice_station__t40 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (1640/1672 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2196718 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.5 | overflow best 0.2983 last 0.4722 rows 1079 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-411262 | col_h10_r2__t1 | 3_5_place_dp | 0.6 | repair_Violations best 446 last 446 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-967542 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (603/603 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2154120 | col_h9_r0_p5__t1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (1263/1263 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-1570849 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-1269818 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.1 h ago (71/77 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-559873 | col_h9_r1__t1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-1437434 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (71/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-246923 | col_h9_r1__t1 | tt_setup_repair | 2.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2874639 | col_h9_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-400537 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 8605.78 last 8605.78 rows 338 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3348959 | col_h9_r2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-3349463 | col_h9_r2__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-224704 | col_h9_r2__t1 | tt_setup_repair | 2.9 | repair_TNS best 24152.1 last 24152.1 rows 65 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-3560904 | dsdv_slice_lepw_mu_LP__t2 | tt_setup_repair | 2.1 | repair_TNS best 71814 last 71814 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_hg_v1__r8dffc461a-536323 | kv3_hg_v1__r8dffc461a | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v7-2193606 | kv3_hgi_v7 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hub_Wi-2961196 | kv3_hub_Wi | 2_1_floorplan | 1.5 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-1092788 | kv3_pc_v1 | 3_3_place_gp | 2.5 | overflow best 0.0989 last 0.0989 rows 46 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-1731481 | kv3_pc_v1 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-964553 | kv3_pc_v1 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v3-1416310 | kv3_pc_v3 | 3_3_place_gp | 2.5 | overflow best 0.0992 last 0.0992 rows 45 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4ne-3138367 | kv3_pv_v4ne | 5_1_grt | 14.8 | last meaningful line 2.0 h ago (296/1304 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-2052327 | slice_station__t44 | 3_3_place_gp | 0.3 | overflow best 0.2772 last 0.2773 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | postcts_gate_TT | 30.7 | last meaningful line 0.3 h ago (1646/1646 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1976422 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.4 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | eco2-base-496068 | eco2-base | signoff | 2.8 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-8466 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 18266.1 last 18266.1 rows 94 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-9469 | col_h9_r1__t1 | tt_setup_repair | 2.9 | repair_TNS best 42606.2 last 42606.2 rows 26 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-4190216 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 17386.4 last 17386.4 rows 98 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-19886 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-21374 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-4182615 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2826 | col_h9_r2__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 21.9 | last meaningful line 0.5 h ago (298/299 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | 5_2_route | 29.6 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 24.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-686590 | col_h9_r2__t1 | 4_1_cts | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-2279455 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-4188146 | col_h10_r2__t1 | pregrt_ff_hold | 3.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 44.9 | repair_TNS best 21093 last 21093 rows 74 | before-window best 22276.8, window best 21093 | PROGRESS: repair_TNS improved 5.3 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-259888 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-kv3_pv_v3e-112796 | kv3_pv_v3e | tt_setup_repair | 5.9 | repair_TNS best 0 last 0 rows 993 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-683461 | serdes__t15 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t3-3984514 | serdes__t3 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-serdes__t4-3112225 | serdes__t4 | pregrt_ff_hold | 2.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 46.8 | drt_violations best 4 last 4 rows 55 | before-window best 4, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-93697 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-1474718 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.2 | last meaningful line 0.8 h ago (1403/1403 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2978985 | ot_s81sl_leaf__t24 | 5_2_route | 18.9 | drt_violations best 523 last 689 rows 29 | before-window best 1621, window best 523 | PROGRESS: drt_violations improved 67.7 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3123819 | ot_s81sl_leaf__t24 | 5_2_route | 18.9 | drt_violations best 101 last 101 rows 51 | before-window best 211, window best 101 | PROGRESS: drt_violations improved 52.1 % in window |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-41240 | serdes__t1 | pregrt_ff_hold | 3.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-410332 | slw_st_a_v1 | 5_2_route | 18.1 | drt_violations best 8 last 8 rows 43 | before-window best 1588, window best 8 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-315699 | col_h10_r2__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1622926 | col_h10_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-2272479 | col_h10_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-392561 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_2_route | 36.3 | drt_violations best 327 last 432 rows 30 | before-window best 374, window best 327 | PROGRESS: drt_violations improved 12.6 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-417389 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-kv3_sys_c-936385 | kv3_sys_c | 5_2_route | 8.7 | drt_violations best 10847 last 10847 rows 4 | before-window best 239535, window best 10847 | PROGRESS: drt_violations improved 95.5 % in window |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 38.9 | drt_violations best 1377 last 3224 rows 27 | before-window best 1768, window best 1377 | PROGRESS: drt_violations improved 22.1 % in window |  |
| epyc2 | dpkit-serdes__t1__clfe1f0815-460888 | serdes__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-97107 | kv3_sys_c | 5_2_route | 18.2 | drt_violations best 27 last 27 rows 21 | before-window best 239535, window best 27 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv5b623e07-271904 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 38.5 | drt_violations best 5 last 5 rows 42 | before-window best 9, window best 5 | PROGRESS: drt_violations improved 44.4 % in window |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3924224 | slw_fw_v1 | 5_2_route | 20.6 | drt_violations best 0 last 0 rows 10 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 38.1 | drt_violations best 28619 last 28619 rows 6 | before-window best 519889, window best 28619 | PROGRESS: drt_violations improved 94.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3253576 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-851635 | col_h9_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-slice_station__t14-3509792 | slice_station__t14 | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 28.7 | last meaningful line 4.1 h ago (1516/1516 lines) | PROGRESS: log still growing |  |
| intel1 | dpkit-cbf_q01_s2-2685215 | cbf_q01_s2 | 5_2_route | 21.0 | drt_violations best 1 last 1 rows 43 | before-window best 177323, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-635841 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1879318 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4039536 | ot_s81sl_leaf__t24 | 5_2_route | 19.6 | drt_violations best 70 last 70 rows 51 | before-window best 132963, window best 70 | PROGRESS: drt_violations improved 99.9 % in window |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-4036357 | sle_hc2 | pregrt_ff_hold | 4.9 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-4131195 | sle_st_a_v2 | 5_2_route | 17.7 | drt_violations best 6780 last 6780 rows 12 | before-window best 16279, window best 6780 | PROGRESS: drt_violations improved 58.4 % in window |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 32.2 | drt_violations best 4769 last 4769 rows 15 | before-window best 6152, window best 4769 | PROGRESS: drt_violations improved 22.5 % in window |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 32.2 | last meaningful line 6.0 h ago (288/1333 lines) | PROGRESS: log still growing |  |

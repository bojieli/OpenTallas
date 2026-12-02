# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 16, 'GRT-LABEL': 26, 'YOUNG': 237, 'NO-DATA': 9, 'KEEP': 9, 'PROGRESS': 35}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 179482 last 179482 rows 1 | before-window best 179482, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 349.354 last 349.354 rows 1 | before-window best 349.354, window best 349.354 | NO-PROGRESS: repair_TNS best 349.354 vs 349.354 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 2214.38 last 2214.38 rows 1 | before-window best 2214.38, window best 2214.38 | NO-PROGRESS: repair_TNS best 2214.38 vs 2214.38 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 2214.38 last 2214.38 rows 1 | before-window best 2214.38, window best 2214.38 | NO-PROGRESS: repair_TNS best 2214.38 vs 2214.38 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 349.354 last 349.354 rows 1 | before-window best 349.354, window best 349.354 | NO-PROGRESS: repair_TNS best 349.354 vs 349.354 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 9.5 | last meaningful line 6.0 h ago (63/63 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3736393 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 9133.43 last 9133.43 rows 1 | before-window best 9133.43, window best 9133.43 | NO-PROGRESS: repair_TNS best 9133.43 vs 9133.43 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 18.9 | last meaningful line 7.8 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (KV-HUB decides; never a |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | pregrt_ff_hold | 10.8 | repair_TNS best 38076.2 last 38076.2 rows 1 | before-window best 38076.2, window best 38076.2 | NO-PROGRESS: repair_TNS best 38076.2 vs 38076.2 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 17.5 | last meaningful line 8.4 h ago (9/9 lines) | NO-PROGRESS: no new non-iteration log line for 8.4 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 9.6 | last meaningful line 8.0 h ago (46/46 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 7.5 | overflow best 0.2983 last 0.4621 rows 1720 | before-window best 0.2983, window best 0.4373 | NO-PROGRESS: overflow best 0.4373 vs 0.2983 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 9.6 | last meaningful line 7.8 h ago (45/45 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 9.6 | last meaningful line 8.8 h ago (47/47 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 9.6 | last meaningful line 8.3 h ago (47/47 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 9.5 | last meaningful line 8.3 h ago (47/47 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 5_1_grt | 8.5 | grt rounds 2 overflow 5:10756 -> 10:6663 | GRT-LABEL: DESIGN-FAIL: overflow 6663 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 3.3 | grt rounds 2 overflow 5:45032 -> 10:33820 | GRT-LABEL: DESIGN-FAIL: overflow 33820 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 17.7 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_pve-2363036 | kv3_pve | 5_1_grt | 0.9 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 9.1 | grt rounds 4 overflow 5:39121 -> 10:13274 -> 15:9136 -> 20:8070 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:1222 -> 10:1089 | GRT-LABEL: DESIGN-FAIL: overflow 1089 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:94492 -> 10:58834 | GRT-LABEL: DESIGN-FAIL: overflow 58834 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_1_grt | 3.7 | grt rounds 2 overflow 5:10168 -> 10:3900 | GRT-LABEL: DESIGN-FAIL: overflow 3900 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 12.7 | grt rounds 3 overflow 5:125127 -> 10:12441 -> 15:8129 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:3638 -> 10:2026 | GRT-LABEL: DESIGN-FAIL: overflow 2026 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: overflow 37806 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 9.8 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 9.7 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: overflow 48713 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: overflow 43438 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:70381 -> 10:48144 | GRT-LABEL: DESIGN-FAIL: overflow 48144 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 13.5 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:1740 -> 10:1562 | GRT-LABEL: DESIGN-FAIL: overflow 1562 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 9.9 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: overflow 40533 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 11.1 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 13.9 | grt rounds 2 overflow 5:56856 -> 10:48223 | GRT-LABEL: DESIGN-FAIL: overflow 48223 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-3335280 | kv3_pv | 5_1_grt | 1.1 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 7.3 | grt rounds 2 overflow 5:17747 -> 10:8987 | GRT-LABEL: DESIGN-FAIL: overflow 8987 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 16.1 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:49599 -> 10:40165 | GRT-LABEL: DESIGN-FAIL: overflow 40165 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1533797 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (70/82 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1804863 | col_h10_r2__t1 | pregrt_ff_hold | 0.9 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.9 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-2450867 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4566 last 0.4566 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2783832 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 1240 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2024570 | col_h9_r0_p5__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6851/6851 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2030413 | col_h9_r0_p5__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6457/6457 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 15.7 | repair_TNS best 207247 last 207247 rows 5 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1838951 | col_h9_r1__t1 | pregrt_ff_hold | 0.9 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2002448 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1868761 | col_h9_r1__t1 | pregrt_ff_hold | 0.8 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2504229 | col_h9_r1__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5511/5511 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | 5_2_route | 5.3 | last meaningful line 0.0 h ago (1275/1276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | 5_1_grt | 5.5 | last meaningful line 0.1 h ago (2319/3348 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | hat_gate_after_FF | 5.1 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (3622/3635 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-2083536 | col_h9_r2__t1 | tt_setup_repair | 0.7 | repair_TNS best 209259 last 209259 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1867841 | col_h9_r2__t1 | pregrt_ff_hold | 0.8 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 15.7 | last meaningful line 0.7 h ago (282/1289 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc10 | dpkit-kv3_pv_v8e-2668173 | kv3_pv_v8e | 4_1_cts | 0.3 | repair_Viol best 259 last 259 rows 321 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-1536775 | serdes__t16 | 3_3_place_gp | 1.0 | overflow best 0.8292 last 0.8444 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1381045 | sle_st_a_v1 | postcts_gate_FF | 1.1 | last meaningful line 0.1 h ago (1036/1036 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t25-1976578 | slice_station__t25 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5093/5093 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t36-1052556 | slice_station__t36 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5935/5935 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t37-2578403 | slice_station__t37 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t38-1990973 | slice_station__t38 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4408/4408 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t40__clc8fb2c8c-2146719 | slice_station__t40 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (3908/3908 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1970606 | slice_station__t50 | pregrt_ff_hold | 0.8 | repair_TNS best 3471.04 last 3471.04 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slice_station__t52-774741 | slice_station__t52 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t7__cl503f4913-1969058 | slice_station__t7 | postcts_gate_TT | 0.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 17.4 | drt_violations best 30679 last 30679 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.1 | last meaningful line 2.3 h ago (61/61 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.2 | last meaningful line 2.8 h ago (61/61 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 6.1 | last meaningful line 2.8 h ago (61/61 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 6.2 | last meaningful line 2.5 h ago (61/61 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-3659951-19909 | 3659951 | signoff | 2.2 | last meaningful line 2.1 h ago (3/3 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | so_2542015_ff_76062 | so_2542015_ff_76062 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc10 | so_2542015_tt_76062 | so_2542015_tt_76062 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | tt_setup_measure_grt | 3.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | 5_2_route | 4.1 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3596135 | col_h10_r1__t1 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (1282/2288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-635253 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 928 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 17.7 | last meaningful line 3.0 h ago (1284/2323 lines) | YOUNG: evidence 3.1 h < 6 h |  |
| epyc13 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-336272 | col_h9_r2__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5165/5165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | postcts_gate_TT | 11.2 | last meaningful line 0.2 h ago (1078/1078 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-990385 | coll_core | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (12425/12425 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-195192 | hd_lep0N_w | 3_3_place_gp | 0.3 | overflow best 0.0162 last 0.1465 rows 65 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1e-457764 | kv3_pv_v1e | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | hat_gate_before_FF | 15.5 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-517561 | ot_s81sl_kv_leaf__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9886 last 0.9886 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t3-302773 | ot_s81sl_kv_leaf__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.3875 last 0.3875 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t5-93484 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 0.4 | overflow best 0.2921 last 0.2921 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t11-92358 | ot_s81sl_leaf__t11 | 3_3_place_gp | 0.4 | last meaningful line 0.2 h ago (116/116 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t31-303214 | ot_s81sl_leaf__t31 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t32-193691 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t33-93051 | ot_s81sl_leaf__t33 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t45-511453 | ot_s81sl_leaf__t45 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5982 last 0.5982 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-810110 | ot_s81sl_leaf__t55 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t68-92721 | ot_s81sl_leaf__t68 | 3_3_place_gp | 0.4 | overflow best 0.6138 last 0.6138 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t69-669360 | ot_s81sl_leaf__t69 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (1472/1472 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t70-730777 | ot_s81sl_leaf__t70 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t18-206657 | slice_station__t18 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3210/3210 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-1755322 | slice_station__t24 | postcts_gate_FF | 1.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-1096566 | slice_station__t24 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (253/254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t42__cl4bd1432c-546910 | slice_station__t42 | 3_3_place_gp | 0.2 | overflow best 0.2377 last 0.2377 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slice_station__t6__cl0755c26e-208099 | slice_station__t6 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2844/2844 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 5_2_route | 7.0 | last meaningful line 0.1 h ago (289/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__clcc9d0155-438082 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5422/5422 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.4 | last meaningful line 1.8 h ago (48/48 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3739936-20262 | 3739936 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-709320-8678 | 709320 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t13_2 | tiles_head_r21_native_tiles_t13_2 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_head_r21_native_tiles_t14_7 | tiles_head_r21_native_tiles_t14_7 | drt | 0.2 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | tt_setup_repair_grt | 3.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-3191116 | cbf_q11 | 5_2_route | 4.4 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 224446 last 224446 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | pregrt_ff_hold | 5.9 | repair_TNS best 92066.4 last 92066.4 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 276930 last 276930 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-3251204 | col_h10_r1__t1 | pregrt_ff_hold | 4.3 | repair_TNS best 86867.4 last 86867.4 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2289857 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 79290.7 last 79290.7 rows 71 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (2334/3522 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (3916/3935 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-400782 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 168182 last 168182 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3729611 | col_h9_r1__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3178791 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3864819 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 30080 last 30080 rows 1 | YOUNG: evidence 2.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3467438 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3468763 | col_h9_r2__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-468752 | col_h9_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 6.0 | repair_TNS best 4537.69 last 4537.69 rows 7 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 6.5 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_2_route | 6.8 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 9.4 | drt_violations best 301390 last 301390 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (5702/5702 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl67389ecd-2318839 | sle_st_a_v1 | postcts_gate_TT | 0.9 | last meaningful line -0.0 h ago (11428/11428 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_2_route | 7.1 | drt_violations best 1856 last 1856 rows 5 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-2372112 | sle_stm_v1 | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (814/814 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-451645 | slice_station__t29 | 5_2_route | 3.8 | drt_violations best 11235 last 11235 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-3416296 | slice_station__t40 | 5_2_route | 3.1 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-3032489 | slice_station__t41 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (5060/5060 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (270/1279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t6__cl54a9ceeb-3054666 | slice_station__t6 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (2951/2951 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl362204c4-1622758 | slice_station__t7 | 5_2_route | 1.4 | drt_violations best 4257 last 4257 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | otc-2276429-6261 | 2276429 | signoff | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-218073 | col_h9_r1__t1 | 3_2_place_iop | 0.5 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-3148248 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-3726466 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-576140 | col_h9_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3589 last 3589 rows 987 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3447402 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4070205 | col_h9_r1__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3740086 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-3146232 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 29926.6 last 29926.6 rows 157 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2925948 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 1143.91 last 1143.91 rows 240 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-3121497 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 31645.1 last 31645.1 rows 152 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-2781744 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 52503.8 last 52503.8 rows 686 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2938881 | col_h9_r2__t1 | tt_setup_repair | 1.4 | repair_TNS best 57624.8 last 57624.8 rows 325 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 33848 last 33848 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3167168 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 100470 last 100470 rows 192 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-2821399 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 6037.54 last 6037.54 rows 173 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 92958.7 last 92958.7 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-3066483 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 7657.26 last 7657.26 rows 203 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (3793/3845 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-4023327 | col_h9_r2__t1 | pregrt_ff_hold | 3.2 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 108008 last 108008 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2741998 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 44014.7 last 44014.7 rows 713 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-hd_host_e-81820 | hd_host_e | 3_5_place_dp | 0.6 | last meaningful line 0.2 h ago (39/39 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-202767 | kv3_pc | 2_1_floorplan | 0.5 | repair_Viol best 7561 last 7561 rows 783 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v12-454053 | kv3_pv_v12 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2n-1688549 | kv3_pv_v2n | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | 5_2_route | 3.4 | drt_violations best 112687 last 112687 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | 5_2_route | 3.4 | drt_violations best 74638 last 74638 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t49-3774712 | slice_station__t49 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t7__cl945bc067-2848911 | slice_station__t7 | 6_report | 3.7 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-602416 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (48/48 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-col-h9-r0-p3--t1--cl0cd90c0e--pv5b02e93b-dump-1325984 | col-h9-r0-p3--t1--cl0cd90c0e--pv5b02e93b-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 103236 last 103236 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 131017 last 131017 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (2312/3383 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 6706.57 last 6706.57 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | 5_2_route | 6.8 | last meaningful line 0.1 h ago (1290/1291 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-525360 | col_h9_r0_p3__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-604687 | col_h9_r0_p3__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-489896 | col_h9_r0_p3__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5799/5799 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 13.6 | last meaningful line 2.0 h ago (1289/2340 lines) | YOUNG: evidence 2.3 h < 6 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_1_grt | 9.0 | last meaningful line 0.2 h ago (2334/3376 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-729878 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-772559 | col_h9_r1__t1 | pregrt_ff_hold | 3.4 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2286339 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-4109034 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 226068 last 226068 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-4123011 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-4083746 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-4093742 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 168655 last 168655 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2700442 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 4794.38 last 4794.38 rows 111 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | 5_1_grt | 5.3 | last meaningful line 0.0 h ago (3782/3814 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-eng__t1-4019339 | eng__t1 | tt_setup_repair | 0.7 | repair_Violations best 2000 last 2000 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3796502 | kv3_hgi_v6 | 3_4_place_resized | 0.8 | repair_Remaining best 53756 last 53756 rows 110 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (13005/13005 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | eco2-base-311273 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-520803-1707 | 520803 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv35382794-891276 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7742 last 0.7742 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-237312 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 120518 last 120518 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-4067401 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-216218 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 81233.5 last 81233.5 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (3817/3842 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 5.6 | last meaningful line 2.3 h ago (318/1327 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 5.7 | last meaningful line 0.5 h ago (318/1323 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | tt_setup_repair_grt | 5.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_2_route | 12.1 | drt_violations best 107783 last 107783 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_2_route | 11.0 | last meaningful line 0.3 h ago (289/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3700473 | kv3_pc_v1 | 3_3_place_gp | 1.5 | overflow best 0.2902 last 0.2902 rows 34 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5n-3163387 | kv3_pv_v5n | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-790378 | serdes__t3 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | pregrt_ff_hold | 10.9 | repair_TNS best 486033 last 486033 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc9 | dpkit-slice_station__t30__cl1653104c-729423 | slice_station__t30 | tt_setup_repair_grt | 0.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 17.4 | drt_violations best 35198 last 35198 rows 2 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 4_1_cts | 3.9 | last meaningful line 0.2 h ago (5586/5586 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-1345054-30082 | 1345054 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2868036-4119 | 2868036 | signoff | 2.1 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-9476-30604 | 9476 | signoff | 1.1 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-998005-22429 | 998005 | signoff | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_plan | tiles_head_r21_native_tiles_plan | plan | 1.8 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t14_14 | tiles_head_r21_native_tiles_t14_14 | drt | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_head_r21_native_tiles_t3_2 | tiles_head_r21_native_tiles_t3_2 | drt | 0.6 | last meaningful line 0.1 h ago (580/580 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-cbn_q00__cl622f65d2-1165909 | cbn_q00 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8826 last 0.8948 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-1228416 | cbx_q10 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4925/4926 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4143434 | col_h10_r0_p1__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (1767/1767 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-4166423 | col_h10_r0_p1__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (1829/1829 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4158899 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r0_p4__t1__pvc9270d09-4141218 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (72/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4128606 | col_h10_r2__t1 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-4184228 | col_h9_r0_p1__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6347/6347 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3913311 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1425526 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-4177191 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7450/7451 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4192877 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6642/6642 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-590695 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1180/1180 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-596134 | col_h9_r0_p2__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (1359/1359 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-4419 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6674/6674 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4186666 | col_h9_r0_p4__t1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6436/6436 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 247487 last 247487 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-274295 | col_h9_r1__t1 | tt_setup_repair | 0.9 | repair_TNS best 33262.9 last 33262.9 rows 310 | YOUNG: stage 0.9 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-280727 | col_h9_r1__t1 | tt_setup_repair | 0.8 | repair_TNS best 76427 last 76427 rows 306 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1432567 | col_h9_r2__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3044729 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 37601.7 last 37601.7 rows 22 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-583029 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 3.7 | overflow best 0.9259 last 0.9259 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.4 | last meaningful line 2.0 h ago (48/48 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v3-499670 | kv3_hgi_v3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.1639 last 0.1639 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v4-1432316 | kv3_pv_v4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v5-498533 | kv3_pv_v5 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.4237 last 0.4237 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-serdes__t15__cla3d02796-1449696 | serdes__t15 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1062511 | sle_hc0 | hat_gate_before_TT | 0.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-3008250 | sle_hc2 | postcts_gate_TT | 1.2 | last meaningful line 0.0 h ago (744/744 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-3456212 | sle_stm_v1 | postcts_gate_TT | 1.1 | last meaningful line 0.1 h ago (814/814 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-3344476 | slice_station__t27 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4234/4234 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-725433 | slice_station__t30 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (460/491 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t42__clcf44e680-1570695 | slice_station__t42 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3228909 | slw_fe_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v3-582829 | slw_fw_v3 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3342621 | slw_st_a_v1 | postcts_gate_TT | 1.1 | last meaningful line 0.2 h ago (1027/1027 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-3061218 | slw_st_a_v2 | postcts_gate_TT | 1.2 | last meaningful line 0.1 h ago (38030/38030 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_c__cl19bb38ef-338549 | slw_su_c | 3_3_place_gp | 0.8 | overflow best 0.5544 last 0.5544 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-585797 | slw_su_l1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5924/5924 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | eco2-base-305204 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | 5_2_route | 13.1 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | tt_setup_repair | 6.9 | repair_TNS best 13672.6 last 13672.6 rows 140 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | pregrt_ff_hold | 6.9 | repair_TNS best 40803.5 last 40803.5 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (3854/3873 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | tt_setup_repair_grt | 12.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_2_route | 9.0 | last meaningful line 0.2 h ago (1271/1272 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | pregrt_ff_hold | 2.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (279/1286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | tt_setup_measure | 2.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | pregrt_ff_hold | 2.6 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 17.0 | drt_violations best 115299 last 115299 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | postcts_gate_TT | 12.3 | last meaningful line 0.0 h ago (1050/1050 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.3 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.7 | last meaningful line 3.0 h ago (49/49 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2596401 | col_h9_r1__t1 | tt_setup_repair | 0.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | pregrt_ff_hold | 5.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | 5_2_route | 5.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | 5_1_grt | 6.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | colh9r2-post-721935 | colh9r2-post | abstract_exact | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-3072821 | col_h9_r2__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-4068946 | col_h9_r2__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | phscan-461277 | phscan | tt_setup_repair | 0.0 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | - | 7.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | 5_1_grt | 4.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-serdes__t1__clfe1f0815-2283208 | serdes__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 9.3 | drt_violations best 488 last 488 rows 23 | before-window best 94243, window best 488 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 17.3 | drt_violations best 4 last 4 rows 49 | before-window best 5, window best 4 | PROGRESS: drt_violations improved 20.0 % in window |  |
| epyc13 | dpkit-serdes__t13-2144154 | serdes__t13 | 3_5_place_dp | 1.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2641474 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | pregrt_ff_hold | 4.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-serdes__t12-2815320 | serdes__t12 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-serdes__t15__cla2127225-2657490 | serdes__t15 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 9.0 | drt_violations best 1 last 1 rows 39 | before-window best 68092, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2825254 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-3215938 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1091244 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_Violations best 0 last 0 rows 21 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-3214043 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-645338 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_Violations best 0 last 0 rows 24 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3209994 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2817125 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3107196 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-2817908 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2728752 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | tt_setup_repair_grt | 3.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | 5_1_grt | 7.0 | repair_TNS best 0 last 0 rows 40 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slice_station__t26-1748422 | slice_station__t26 | 5_1_grt | 1.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.4 | repair_Violations best 165 last 165 rows 35 | before-window best 131363, window best 165 | PROGRESS: repair_Violations improved 99.9 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-788603 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 0 last 0 rows 23 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 17.2 | drt_violations best 74 last 74 rows 36 | before-window best 105, window best 74 | PROGRESS: drt_violations improved 29.5 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-569579 | col_h9_r2__t1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-133511 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-133261 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-134986 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 94 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_1_grt | 2.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 4_1_cts | 2.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |

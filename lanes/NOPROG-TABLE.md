# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 16:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 31, 'YOUNG': 225, 'NO-DATA': 16, 'EXCLUDED': 2, 'KEEP': 6, 'PROGRESS': 25}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 13.7 | last meaningful line 13.3 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 13.2 | drt_violations best 1 last 1 rows 53 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 205.12 last 205.12 rows 1 | before-window best 205.12, window best 205.12 | NO-PROGRESS: repair_TNS best 205.12 vs 205.12 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 33247.6 last 33247.6 rows 1 | before-window best 33247.6, window best 33247.6 | NO-PROGRESS: repair_TNS best 33247.6 vs 33247.6 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 2186.47 last 2186.47 rows 1 | before-window best 2186.47, window best 2186.47 | NO-PROGRESS: repair_TNS best 2186.47 vs 2186.47 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 17.4 | drt_violations best 1 last 1 rows 54 | before-window best 1, window best 1 | NO-PROGRESS: drt_violations best 1 vs 1 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 7.1 | last meaningful line 6.3 h ago (47/47 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 13.2 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 15.2 | grt rounds 2 overflow 5:1402 -> 10:1026 | GRT-LABEL: DESIGN-FAIL: overflow 1026 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 5_1_grt | 6.0 | grt rounds 2 overflow 5:21971 -> 10:6055 | GRT-LABEL: DESIGN-FAIL: overflow 6055 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | 5_1_grt | 0.8 | grt rounds 2 overflow 5:44871 -> 10:33638 | GRT-LABEL: DESIGN-FAIL: overflow 33638 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 13.0 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc2 | dpkit-cbf_q11-3191116 | cbf_q11 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:13746 -> 10:4649 | GRT-LABEL: DESIGN-FAIL: overflow 4649 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 15.5 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 6.8 | grt rounds 3 overflow 5:39121 -> 10:13274 -> 15:9136 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_1_grt | 0.9 | grt rounds 2 overflow 5:19041 -> 10:1239 | GRT-LABEL: DESIGN-FAIL: overflow 1239 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:92429 -> 10:38922 | GRT-LABEL: DESIGN-FAIL: overflow 38922 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_1_grt | 1.2 | grt rounds 2 overflow 5:13945 -> 10:4641 | GRT-LABEL: DESIGN-FAIL: overflow 4641 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 10.2 | grt rounds 2 overflow 5:125127 -> 10:12441 | GRT-LABEL: DESIGN-FAIL: overflow 12441 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:52535 -> 10:37806 | GRT-LABEL: DESIGN-FAIL: overflow 37806 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 7.3 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 7.2 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: overflow 48713 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 7.1 | grt rounds 2 overflow 5:72710 -> 10:48713 | GRT-LABEL: DESIGN-FAIL: overflow 48713 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 7.2 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: overflow 43438 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 11.0 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 7.7 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: overflow 40533 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:51967 -> 10:48466 | GRT-LABEL: DESIGN-FAIL: overflow 48466 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:18073 -> 10:15624 | GRT-LABEL: DESIGN-FAIL: overflow 15624 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 4.8 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 4.8 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 4.8 | grt rounds 2 overflow 5:17747 -> 10:8987 | GRT-LABEL: DESIGN-FAIL: overflow 8987 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 9.6 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 13.6 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | 5_1_grt | 12.9 | grt rounds 2 overflow 5:55716 -> 10:38318 | GRT-LABEL: DESIGN-FAIL: overflow 38318 at round 10 > 1000 |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2912313 | col_h10_r0_p1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2585801 | col_h10_r0_p4__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3019693 | col_h9_r0_p2__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (318/318 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2997984 | col_h9_r0_p2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 13.2 | repair_TNS best 291453 last 291453 rows 3 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2203957 | col_h9_r1__t1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 19168 last 19168 rows 107 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 2382.54 last 2382.54 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-coll_core-345109 | coll_core | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-2621805 | kv3_pv_v5ne | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (282/1289 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla3d02796-3016893 | serdes__t15 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 12.9 | drt_violations best 11149 last 11149 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t52-2213360 | slice_station__t52 | 3_3_place_gp | 0.4 | overflow best 0.3181 last 0.3268 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 14.9 | last meaningful line 0.3 h ago (299/300 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_4_place_resized | 3.6 | last meaningful line 0.1 h ago (962/962 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 3.7 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 3.6 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.7 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 1.9 | last meaningful line 1.5 h ago (1514/1514 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | so_2374863_ff_47488 | so_2374863_ff_47488 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_2374863_tt_47488 | so_2374863_tt_47488 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_2444867_ff_47286 | so_2444867_ff_47286 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | so_2444867_tt_47286 | so_2444867_tt_47286 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | die-integ-s81-866fe-kit | die-integ-s81-866fe-kit | kit | 0.5 | last meaningful line -0.0 h ago (12513/12513 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 6.8 | drt_violations best 525 last 525 rows 16 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8038/8038 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3235067 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4015 last 0.4015 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3475969 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8487 last 0.8602 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3360705 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8596 last 0.8596 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 8.7 | last meaningful line 0.5 h ago (277/1286 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_5_place_dp | 4.4 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 3_4_place_resized | 3.6 | last meaningful line 0.3 h ago (663/663 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-2503308 | kv3_pve | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5839/5839 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-2748583 | kv3_pve | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5763/5763 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-30749 | slice_station__t24 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | tt_setup_measure_grt | 4.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.9 | overflow best 0.8785 last 0.8795 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2240837 | svc_hi_dsdv_svc_rs__t2_att | 3_4_place_resized | 0.9 | repair_Remaining best 413761 last 413761 rows 31 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | eco2-base-4149692 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2062083-16852 | 2062083 | deck_pin | 0.9 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3261036-25189 | 3261036 | shorts | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3362534-30285 | 3362534 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3560819-12811 | 3560819 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.3 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3874375-16450 | 3874375 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-47479-21332 | 47479 | gen_lint_check | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5751/5751 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-139213 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3306 last 3306 rows 890 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-66932 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.5 | repair_Violations best 42 last 122 rows 17 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | tt_setup_repair | 3.7 | repair_TNS best 48681.8 last 48681.8 rows 59 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 40871 last 40871 rows 525 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-121911 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.2 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-288141 | col_h9_r0_p4__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 902 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-400782 | col_h9_r1__t1 | tt_setup_repair | 1.6 | repair_TNS best 132409 last 132409 rows 125 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 12635.9 last 12635.9 rows 46 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 13156.2 last 13156.2 rows 37 | YOUNG: stage 1.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3729611 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 83981.2 last 83981.2 rows 143 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 2309.15 last 2309.15 rows 196 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3178791 | col_h9_r1__t1 | tt_setup_repair | 2.1 | repair_TNS best 56849.3 last 56849.3 rows 463 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3257652 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 113221 last 113221 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 12016.8 last 12016.8 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 37013.9 last 37013.9 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3864819 | col_h9_r2__t1 | tt_setup_repair | 1.7 | repair_Violations best 133 last 133 rows 12 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | pregrt_ff_hold | 1.6 | repair_TNS best 83550.7 last 83550.7 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3467438 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 5389.66 last 5389.66 rows 176 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3468763 | col_h9_r2__t1 | tt_setup_repair | 1.9 | repair_TNS best 5875.76 last 5875.76 rows 180 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 118327 last 118327 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-468752 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 6942.29 last 6942.29 rows 150 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | 5_1_grt | 3.8 | last meaningful line -0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | tt_setup_measure_grt | 4.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (1317/1934 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 3.4 | repair_Violations best 8171 last 8171 rows 67 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | postcts_gate_TT | 6.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 7.2 | last meaningful line 0.4 h ago (299/300 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_fw_v2__cl69f5e854-179420 | sle_fw_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 6_report | 10.9 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | 5_2_route | 4.9 | last meaningful line 0.1 h ago (281/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 6.8 | drt_violations best 99 last 99 rows 13 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3486411 | slice_station__t24 | 5_2_route | 1.9 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-451645 | slice_station__t29 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (522/529 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-3416296 | slice_station__t40 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4000/4000 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t43-273317 | slice_station__t43 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t48-4182409 | slice_station__t48 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (440/445 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_447527_ff_81084 | so_447527_ff_81084 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc2 | so_447527_tt_81084 | so_447527_tt_81084 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-249132 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-3343133 | col_h10_r0_p4__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3183975 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.5 h ago (70/85 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-522861 | col_h9_r0_p3__t1 | 2_2_floorplan_macro | 0.3 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-1040191 | col_h9_r0_p3__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvee6f8140-396447 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-1091244 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4070205 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 80655.5 last 80655.5 rows 139 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1084580 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 7736.92 last 7736.92 rows 152 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | tt_setup_repair | 1.5 | repair_TNS best 12025.8 last 12025.8 rows 123 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 79889.5 last 79889.5 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | tt_setup_repair | 0.9 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-2850490 | kv3_pv_v12 | 3_3_place_gp | 1.2 | overflow best 0.1976 last 0.1976 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_SD_v1-382195 | kv3_sys_SD_v1 | 3_3_place_gp | 0.4 | overflow best 0.0999 last 0.0999 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-3546547 | serdes__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | postcts_gate_TT | 0.9 | last meaningful line 0.1 h ago (810/810 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | postcts_gate_TT | 0.9 | last meaningful line 0.3 h ago (38953/38953 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__clcedefe91-147916 | slice_station__t30 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-566260 | slice_station__t40 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t7__cl362204c4-332410 | slice_station__t7 | 3_3_place_gp | 0.4 | overflow best 0.2255 last 0.2312 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slice_station__t7__cl945bc067-2848911 | slice_station__t7 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-602416 | svc_hi_dsdv_svc_rs__t4_att | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (370/370 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1095815-18619 | 1095815 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6696/6696 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 41771.2 last 41771.2 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 40803.5 last 40803.5 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 33874.1 last 33874.1 rows 173 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.8 | last meaningful line 1.8 h ago (70/108 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | pregrt_ff_hold | 1.2 | repair_TNS best 66587.6 last 66587.6 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | hat_gate_before_TT | 4.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3067643 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 343 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3097121 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3023 last 3023 rows 536 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-729878 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-772559 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2286339 | col_h9_r1__t1 | tt_setup_repair | 2.0 | repair_TNS best 24163.3 last 24163.3 rows 463 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-4083746 | col_h9_r1__t1 | tt_setup_repair | 1.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 860.648 last 860.648 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.5 | repair_TNS best 72868 last 72868 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 7.2 | last meaningful line 2.0 h ago (318/1328 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (12772/12772 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | generate_abstract | 14.1 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-1993958 | serdes__t16 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (170/170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t26-2437203 | slice_station__t26 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v3-3601631 | slw_fw_v3 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 7.3 | last meaningful line 4.5 h ago (49/49 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 7.0 | last meaningful line 3.5 h ago (63/63 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | eco-abs-3564798 | eco-abs | generate_abstract | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2286580-16661 | 2286580 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | pregrt_ff_hold | 1.6 | repair_Violations best 454 last 454 rows 11 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1542924 | cbn_q11 | 3_3_place_gp | 0.6 | overflow best 0.1497 last 0.1497 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | pregrt_ff_hold | 6.1 | repair_TNS best 81793.4 last 81793.4 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1128745 | col_h9_r0_p5__t1 | 3_4_place_resized | 0.8 | repair_Remaining best 125656 last 125656 rows 26 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 7277.19 last 7277.19 rows 83 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-4067401 | col_h9_r1__t1 | tt_setup_repair | 1.6 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3736393 | col_h9_r2__t1 | pregrt_ff_hold | 1.8 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (318/319 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | tt_setup_measure | 3.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_2_route | 8.4 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_2_route | 9.8 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 16.7 | last meaningful line 5.5 h ago (59/59 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-4095586 | kv3_pv_v3 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 11.6 | last meaningful line 0.5 h ago (279/1285 lines) | YOUNG: evidence 1.0 h < 6 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | abstract_exact | 14.7 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-1438240 | serdes__t15 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3894704 | serdes__t3 | 3_3_place_gp | 1.7 | overflow best 0.1968 last 0.1975 rows 129 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | tt_setup_repair | 8.6 | repair_TNS best 94230.1 last 94230.1 rows 535 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | merged_gds_drc | 15.9 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t36-1172396 | slice_station__t36 | 3_4_place_resized | 0.8 | repair_Remaining best 191067 last 191067 rows 40 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slice_station__t51-1348787 | slice_station__t51 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 16.3 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 15.1 | drt_violations best 164951 last 164951 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | pregrt_ff_hold | 8.5 | repair_TNS best 2.14491e+06 last 2.14491e+06 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (5262/5262 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | abstract_exact | 16.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1106830 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.8 | overflow best 0.6815 last 0.6815 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | drd_head_r21_native_hd_tile_m45_pruned_cut | drd_head_r21_native_hd_tile_m45_pruned_cut | cut | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1327593-25972 | 1327593 | signoff | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2539787-17313 | 2539787 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3469433-30535 | 3469433 | signoff | 2.0 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | so_363303_ff_94604 | so_363303_ff_94604 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc9 | so_363303_tt_94604 | so_363303_tt_94604 | signoff | 1.2 |  | NO-DATA: empty log |  |
| epyc9 | tiles_head_r21_native_tiles_plan | tiles_head_r21_native_tiles_plan | plan | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.0 | last meaningful line 1.8 h ago (70/109 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 133988 last 133988 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | tt_setup_repair | 3.0 | repair_TNS best 81107.7 last 81107.7 rows 279 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | tt_setup_repair | 2.7 | repair_TNS best 85684.2 last 85684.2 rows 139 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | tt_setup_repair | 3.0 | repair_TNS best 2408.21 last 2408.21 rows 215 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-451755 | col_h9_r2__t1 | tt_setup_repair | 1.6 | repair_TNS best 81103.1 last 81103.1 rows 149 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.8 | overflow best 0.1947 last 0.1947 rows 74 | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 2.9 | repair_Remaining best 346052 last 346052 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v7-3516452 | kv3_pv_v7 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-17035 | serdes__t15 | 3_3_place_gp | 1.8 | overflow best 0.4978 last 0.4978 rows 84 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 14.2 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 17.4 | drt_violations best 112687 last 112687 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 15.9 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | 5_2_route | 4.8 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-1769460 | slice_station__t27 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t6__cl0755c26e-2373911 | slice_station__t6 | 3_3_place_gp | 0.5 | overflow best 0.198 last 0.198 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 4.8 | last meaningful line 0.2 h ago (9105/9105 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | 5_2_route | 4.8 | drt_violations best 72383 last 72383 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 4.8 | drt_violations best 57266 last 57266 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | so_3055666_ff_94405 | so_3055666_ff_94405 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel1 | so_3055666_tt_94405 | so_3055666_tt_94405 | signoff | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | postcts_gate_TT | 10.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.4 | last meaningful line 3.0 h ago (70/119 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.4 | last meaningful line 3.5 h ago (70/108 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1157/1157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t13-2035592 | serdes__t13 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-1989770 | serdes__t14 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-2014536 | serdes__t15 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2005918 | serdes__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t1__clfe1f0815-2081435 | serdes__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2029422 | serdes__t3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 14.5 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 9.8 | last meaningful line 0.1 h ago (1312/2097 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 7.1 | last meaningful line 5.5 h ago (46/46 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.0 | overflow best 0.2983 last 0.4769 rows 1064 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.8 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 7.1 | last meaningful line 5.3 h ago (45/45 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.2 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.0 | last meaningful line 1.3 h ago (48/48 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 7.1 | last meaningful line 5.8 h ago (47/47 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.8 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 7.0 | last meaningful line 5.8 h ago (47/47 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1629669 | kv3_pc_v1 | 3_3_place_gp | 1.1 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1625121 | kv3_pc_v1 | 3_3_place_gp | 1.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | pregrt_ff_hold | 3.6 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 4.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | pregrt_ff_hold | 3.0 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-serdes__t2-736286 | serdes__t2 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 14.8 | drt_violations best 4 last 4 rows 49 | before-window best 83, window best 4 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc13 | kvpve-prefresh-3361808 | kvpve-prefresh | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-3251204 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 4.7 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-3148248 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-3726466 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3447402 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-645338 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3740086 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-4023327 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-256712 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | tt_setup_repair_grt | 11.1 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-4109034 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-4123011 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-4093742 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2700442 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-237312 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-216218 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | tt_setup_repair_grt | 8.7 | repair_Violations best 0 last 0 rows 19 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 15.0 | drt_violations best 89 last 89 rows 34 | before-window best 132, window best 89 | PROGRESS: drt_violations improved 32.6 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 13.7 | drt_violations best 3 last 3 rows 50 | before-window best 5, window best 3 | PROGRESS: drt_violations improved 40.0 % in window |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 15.9 | drt_violations best 1 last 1 rows 48 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 15.0 | last meaningful line 5.9 h ago (9/9 lines) | PROGRESS: log still growing |  |

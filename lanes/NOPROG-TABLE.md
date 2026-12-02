# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-01 16:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 25, 'NO-DATA': 8, 'YOUNG': 213, 'EXCLUDED': 2, 'KEEP': 6, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | drdfull_full5_qc_7b32_drt | drdfull_full5_qc_7b32_drt | drt | 13.2 | last meaningful line 12.8 h ago (1436/1436 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3915587 | col_h9_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 349.354 last 349.354 rows 1 | before-window best 349.354, window best 349.354 | NO-PROGRESS: repair_TNS best 349.354 vs 349.354 before window: < 2 % in 2 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 172512 last 172512 rows 1 | before-window best 172512, window best - | NO-PROGRESS: no new repair_TNS row in 2 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc10 | dpkit-kv3_pv_v2ne-2539065 | kv3_pv_v2ne | 5_1_grt | 12.7 | grt rounds 2 overflow 5:59949 -> 10:37334 | GRT-LABEL: DESIGN-FAIL: overflow 37334 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3320511 | coll_core | 5_1_grt | 8.2 | grt rounds 2 overflow 5:23111 -> 10:7248 | GRT-LABEL: DESIGN-FAIL: overflow 7248 at round 10 > 1000 |  |
| epyc13 | dpkit-coll_core-3405214 | coll_core | 5_1_grt | 5.5 | grt rounds 2 overflow 5:21971 -> 10:6055 | GRT-LABEL: DESIGN-FAIL: overflow 6055 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v4ne-1118323 | kv3_pv_v4ne | 5_1_grt | 12.5 | grt rounds 2 overflow 5:51454 -> 10:34921 | GRT-LABEL: DESIGN-FAIL: overflow 34921 at round 10 > 1000 |  |
| epyc2 | dpkit-cbn_q01__cld9ff4c40-978174 | cbn_q01 | 5_1_grt | 14.7 | grt rounds 2 overflow 5:1235 -> 10:1138 | GRT-LABEL: DESIGN-FAIL: overflow 1138 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hgi_v6-3609559 | kv3_hgi_v6 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:47474 -> 10:35975 | GRT-LABEL: DESIGN-FAIL: overflow 35975 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541219 | serdes__t13 | 5_1_grt | 6.1 | grt rounds 5 overflow 5:28464 -> 10:23057 -> 15:18392 -> 20:15455 -> 25:12814 | GRT-LABEL: DESIGN-FAIL: overflow 23057 at round 10 > 1000 |  |
| epyc2 | dpkit-serdes__t13-1541515 | serdes__t13 | 5_1_grt | 6.1 | grt rounds 3 overflow 5:39121 -> 10:13274 -> 15:9136 | GRT-LABEL: DESIGN-FAIL: overflow 13274 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3386549 | cbf_q00 | 5_1_grt | 0.4 | grt rounds 2 overflow 5:19155 -> 10:1237 | GRT-LABEL: DESIGN-FAIL: overflow 1237 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2072083 | kv3_hg_v1__r8dffc461a | 5_1_grt | 6.8 | grt rounds 2 overflow 5:43550 -> 10:35409 | GRT-LABEL: DESIGN-FAIL: overflow 35409 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hg_v1p5-2398632 | kv3_hg_v1p5 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:59761 -> 10:43438 | GRT-LABEL: DESIGN-FAIL: overflow 43438 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2835659 | kv3_pv_v4e | 5_1_grt | 10.5 | grt rounds 2 overflow 5:61339 -> 10:42853 | GRT-LABEL: DESIGN-FAIL: overflow 42853 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg-820898 | kv3_hg | 5_1_grt | 7.2 | grt rounds 2 overflow 5:47185 -> 10:40533 | GRT-LABEL: DESIGN-FAIL: overflow 40533 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1__r88f4bfb40-3736150 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:43265 -> 10:35019 | GRT-LABEL: DESIGN-FAIL: overflow 35019 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl141fc26e-1313175 | kv3_hgi_v1 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:51967 -> 10:48466 | GRT-LABEL: DESIGN-FAIL: overflow 48466 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v1__cl42bc8b12-706140 | kv3_hgi_v1 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:47491 -> 10:44502 | GRT-LABEL: DESIGN-FAIL: overflow 44502 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v3-3786661 | kv3_hgi_v3 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:54753 -> 10:24649 | GRT-LABEL: DESIGN-FAIL: overflow 24649 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v4-3782081 | kv3_hgi_v4 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:18073 -> 10:15624 | GRT-LABEL: DESIGN-FAIL: overflow 15624 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v7-3674681 | kv3_hgi_v7 | 5_1_grt | 8.3 | grt rounds 2 overflow 5:47073 -> 10:41220 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v6e-76847 | kv3_pv_v6e | 5_1_grt | 11.1 | grt rounds 2 overflow 5:58887 -> 10:45596 | GRT-LABEL: DESIGN-FAIL: overflow 45596 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-664116 | kv3_pv | 5_1_grt | 4.3 | grt rounds 2 overflow 5:63613 -> 10:54774 | GRT-LABEL: DESIGN-FAIL: overflow 54774 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pve-854008 | kv3_pve | 5_1_grt | 4.3 | grt rounds 2 overflow 5:85411 -> 10:50441 | GRT-LABEL: DESIGN-FAIL: overflow 50441 at round 10 > 1000 |  |
| intel1 | dpkit-sle_su_c-862048 | sle_su_c | 5_1_grt | 4.3 | grt rounds 2 overflow 5:17747 -> 10:8987 | GRT-LABEL: DESIGN-FAIL: overflow 8987 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hgi_v8-693418 | kv3_hgi_v8 | 5_1_grt | 9.1 | grt rounds 2 overflow 5:60066 -> 10:42011 | GRT-LABEL: DESIGN-FAIL: overflow 42011 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_pv_v6ne-2580796 | kv3_pv_v6ne | 5_1_grt | 13.1 | grt rounds 2 overflow 5:77102 -> 10:41145 | GRT-LABEL: DESIGN-FAIL: overflow 41145 at round 10 > 1000 |  |
| epyc10 | ap-render-2607af116782-1893808 | ap-render-2607af116782 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2700257 | col_h9_r1__t1 | 5_1_grt | 12.7 | repair_TNS best 311569 last 311569 rows 6 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-1707406 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 53771.5 last 53771.5 rows 641 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-1317305 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-2120088 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 26500.2 last 26500.2 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-1753044 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2397076 | col_h9_r2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 7441.61 last 7441.61 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1135364 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-108941 | col_h9_r2__t1 | tt_setup_repair | 1.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-345109 | coll_core | 3_3_place_gp | 0.8 | overflow best 0.4547 last 0.4547 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t5-1047321 | ot_s81sl_kv_leaf__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8077 last 0.8077 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-serdes__t13-1899710 | serdes__t13 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3104691 | sle_hc0 | 5_2_route | 12.4 | drt_violations best 96309 last 96309 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-127165 | sle_hc2 | abstract_exact | 14.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t50__cld84c9e24-1328905 | slice_station__t50 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t51-353325 | slice_station__t51 | abstract_exact | 14.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t8-1775755 | slice_station__t8 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-374123 | slw_fe_v2 | 5_2_route | 14.4 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-618106 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.1 | overflow best 0.2983 last 0.2983 rows 38 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t4-491665 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 3.2 | repair_Remaining best 560325 last 560325 rows 230 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-698609 | svc_lo_dsdv_svc_rs__t5 | 3_4_place_resized | 3.1 | repair_Remaining best 662563 last 662563 rows 153 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-574446 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 3.2 | repair_Remaining best 598551 last 598551 rows 203 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | drdfull_full5_s81_c085_drt | drdfull_full5_s81_c085_drt | drt | 1.4 | last meaningful line 1.0 h ago (1514/1514 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-1844101-13365 | 1844101 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q01-2184719 | cbf_q01 | 5_2_route | 6.3 | drt_violations best 565 last 565 rows 15 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cldd6ea846-1960735 | cbn_q01 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7524/7524 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-2691948 | col_h9_r1__t1 | 5_1_grt | 14.7 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc13 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-501177 | col_h9_r2__t1 | abstract_exact | 4.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-coll_core-1284306 | coll_core | 3_4_place_resized | 0.9 | last meaningful line 0.1 h ago (382/382 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-1576005 | kv3_hub_Wi | 3_4_place_resized | 3.9 | last meaningful line 0.3 h ago (668/668 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-2707817 | kv3_hub_Wi | 3_3_place_gp | 3.1 | overflow best 0.0911 last 0.0911 rows 89 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4e-2402590 | kv3_pv_v4e | tt_setup_repair | 0.3 | repair_Viol best 933 last 933 rows 60 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pve-2503308 | kv3_pve | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (5209/5209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pve-2748583 | kv3_pve | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl64811a5d-2377348 | slice_station__t24 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3030914 | slice_station__t24 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1419669 | slw_hc3 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (188/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-2047187 | svc_hi_dsdv_svc_rs__t1 | 2_2_floorplan_macro | 0.4 | last meaningful line -0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2240837 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1836504-15583 | 1836504 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2062083-16852 | 2062083 | macros_only_1 | 0.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3053416-13987 | 3053416 | run | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q01_s2-3504677 | cbf_q01_s2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q11-3191116 | cbf_q11 | 5_1_grt | 1.4 | grt_overflow best 1 last 1 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-4075228 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.8 | last meaningful line 2.8 h ago (70/123 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-1000392 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 | last meaningful line 2.0 h ago (70/103 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-1174491 | col_h10_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 157888 last 157888 rows 86 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h10_r1__t1__cld01bb4ae-3251204 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.3 | last meaningful line 0.3 h ago (70/78 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-4077441 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 165134 last 165134 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-304119 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-302867 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-4080361 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 | repair_TNS best 58429 last 58429 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3912693 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 36408.3 last 36408.3 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-1179345 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 52787.7 last 52787.7 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1240733 | col_h9_r1__t1 | tt_setup_repair | 2.8 | repair_TNS best 22510.8 last 22510.8 rows 5 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-400782 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2323515 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 60139.6 last 60139.6 rows 202 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-508641 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-2630774 | col_h9_r1__t1 | tt_setup_repair | 1.7 | repair_TNS best 89198.2 last 89198.2 rows 117 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3913298 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 103338 last 103338 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-3729611 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (71/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2363237 | col_h9_r1__t1 | tt_setup_repair | 1.9 | repair_TNS best 43415 last 43415 rows 256 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3178791 | col_h9_r1__t1 | tt_setup_repair | 1.4 | repair_TNS best 196338 last 196338 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3914126 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3257652 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 2373.12 last 2373.12 rows 51 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1242559 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 106942 last 106942 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-1311607 | col_h9_r2__t1 | pregrt_ff_hold | 2.7 | repair_TNS best 132581 last 132581 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-3864819 | col_h9_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 92084.8 last 92084.8 rows 102 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-445597 | col_h9_r2__t1 | tt_setup_repair | 0.8 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3467438 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 68280 last 68280 rows 271 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-3468763 | col_h9_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 78594.7 last 78594.7 rows 298 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3684462 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 31090.4 last 31090.4 rows 155 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-468752 | col_h9_r2__t1 | tt_setup_repair | 0.8 | repair_TNS best 126132 last 126132 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-dsdv_slice_lepe_mu_LP__t2-900981 | dsdv_slice_lepe_mu_LP__t2 | pregrt_ff_hold | 3.0 | repair_TNS best 42052.4 last 42052.4 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | dpkit-hd_mesh-3644787 | hd_mesh | tt_setup_repair | 4.1 | repair_TNS best 8168.73 last 8168.73 rows 1663 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4091062 | ot_s81sl_leaf__t24 | tt_setup_measure_grt | 3.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t32-137377 | ot_s81sl_leaf__t32 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (280/1286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-ot_s81sl_leaf__t6-1381965 | ot_s81sl_leaf__t6 | pregrt_ff_hold | 2.6 | repair_TNS best 752563 last 752563 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc2 | dpkit-serdes__t14-1208863 | serdes__t14 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1644111 | sle_hc0 | 5_2_route | 10.2 | drt_violations best 8034 last 8034 rows 2 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3650382 | sle_st_a_v1 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (1024/1024 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1570651 | sle_st_a_v2 | 5_2_route | 6.0 | drt_violations best 1049 last 1049 rows 9 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t12-3460889 | slice_station__t12 | 5_2_route | 1.2 | drt_violations best 2487 last 2487 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slice_station__t24__cleece78ec-3486411 | slice_station__t24 | postcts_gate_FF | 1.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-451645 | slice_station__t29 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (276/428 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t40__cl1ea9de02-3416296 | slice_station__t40 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-2847555 | cbf_q11 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (290/1299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-3343133 | col_h10_r0_p4__t1 | 3_2_place_iop | 0.4 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3183975 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (70/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-3148248 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-3726466 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 16 last 16 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-3477059 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.3486 last 0.3486 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-3381553 | col_h9_r2__t1 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-2588429 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 77813.8 last 77813.8 rows 244 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd2454d1a-2581285 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 84727.8 last 84727.8 rows 228 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-2589677 | col_h9_r2__t1 | tt_setup_repair | 1.0 | repair_TNS best 12763.6 last 12763.6 rows 251 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-3547491 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12-2850490 | kv3_pv_v12 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8546 last 0.8546 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-serdes__t1__clb45db5be-3546547 | serdes__t1 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-3441015 | sle_hc0 | hat_gate_before_FF | 0.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3339401 | sle_st_a_v2 | postcts_gate_TT | 0.4 | last meaningful line 0.0 h ago (967/967 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__clcedefe91-147916 | slice_station__t30 | 2_3_floorplan_tapcell | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t6__cl54a9ceeb-3220122 | slice_station__t6 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t7__cl503f4913-3805070 | slice_station__t7 | 3_3_place_gp | 0.3 | overflow best 0.2102 last 0.2219 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slice_station__t7__cl945bc067-2848911 | slice_station__t7 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (441/472 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-153844-25534 | 153844 | run | 0.0 | last meaningful line 0.0 h ago (408/408 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-182674-603 | 182674 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-83499-12785 | 83499 | run | 0.1 | last meaningful line 0.0 h ago (672/672 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-744387 | cbn_q00 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (6009/6009 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 9.7 | last meaningful line 0.8 h ago (1291/2301 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1330423 | col_h10_r1__t1 | tt_setup_repair | 3.6 | repair_TNS best 16634.1 last 16634.1 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3752328 | col_h10_r1__t1 | pregrt_ff_hold | 6.0 | repair_TNS best 40803.5 last 40803.5 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-160242 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.3 | last meaningful line 1.3 h ago (70/108 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3979185 | col_h10_r2__t1 | tt_setup_repair | 0.7 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2082764 | col_h10_r2__t1 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2528883 | col_h9_r0_p4__t1 | 5_1_grt | 10.6 | last meaningful line 0.0 h ago (3831/3831 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-969697 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 176448 last 176448 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2286339 | col_h9_r1__t1 | tt_setup_repair | 1.5 | repair_TNS best 93847.3 last 93847.3 rows 120 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-4109034 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-4123011 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-4083746 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-4093742 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-996501 | col_h9_r1__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-4161688 | col_h9_r1__t1 | pregrt_ff_hold | 4.1 | repair_TNS best 72250.3 last 72250.3 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-174862 | col_h9_r2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_LP__t2-362848 | dsdv_slice_lepw_mus_LP__t2 | pregrt_ff_hold | 4.0 | repair_TNS best 63808.4 last 63808.4 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-2391842 | kv3_hg_v1__r889141819 | 5_1_grt | 6.7 | last meaningful line 1.8 h ago (318/1328 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-2379230 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 6.7 | last meaningful line 2.0 h ago (318/1328 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2675988 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 6.6 | last meaningful line 1.8 h ago (318/1328 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-2401073 | kv3_hg_v1p6 | 5_1_grt | 6.7 | last meaningful line 1.5 h ago (318/1327 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-3724594 | kv3_pv_v12e | 4_1_cts | 0.9 | repair_Viol best 126 last 126 rows 165 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-566811 | seqhost__t1 | 6_report | 13.6 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-1993958 | serdes__t16 | hold_gate | 1.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2091321 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 6.8 | last meaningful line 4.0 h ago (49/49 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2048145 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 6.8 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2904017 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 6.5 | last meaningful line 3.0 h ago (63/63 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | eco2-fin-1177122 | eco2-fin | 6_report | 0.3 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1462127-31880 | 1462127 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1649904-13688 | 1649904 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | qc-east-target-cl17_w55_1201 | qc-east-target-cl17_w55_1201 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | qc-east-target-cl17_w55_tt_1201 | qc-east-target-cl17_w55_tt_1201 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01-3926691 | cbf_q01 | tt_setup_repair | 1.1 | repair_TNS best 130120 last 130120 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-1542924 | cbn_q11 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 81793.4 last 81793.4 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1128745 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line -0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-2401857 | col_h9_r1__t1 | tt_setup_repair | 2.2 | repair_TNS best 24610.6 last 24610.6 rows 430 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-237312 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.0 h ago (71/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-4067401 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (71/96 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-216218 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.1 h ago (71/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2703529 | col_h9_r2__t1 | pregrt_ff_hold | 2.0 | repair_TNS best 79315.8 last 79315.8 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1077781 | col_h9_r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4626 last 0.4692 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-3736393 | col_h9_r2__t1 | tt_setup_repair | 1.3 | repair_TNS best 11301.5 last 11301.5 rows 322 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p3__r8c662a835-1367745 | kv3_hg_v1p3__r8c662a835 | tt_setup_repair | 3.0 | repair_TNS best 677.298 last 677.298 rows 409 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi-4183315 | kv3_hgi | 5_2_route | 7.9 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2558076 | kv3_hgi_v2 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (277/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-1659075 | kv3_hub_C | 3_5_place_dp | 16.2 | last meaningful line 5.0 h ago (59/59 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-4095586 | kv3_pv_v3 | 3_3_place_gp | 1.0 | overflow best 0.2778 last 0.3161 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-native59-1032838 | native59 | abstract_exact | 14.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t15__cla3d02796-1438240 | serdes__t15 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t3-3894704 | serdes__t3 | 3_3_place_gp | 1.2 | overflow best 0.8425 last 0.8549 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3920551 | sle_ctl | tt_setup_repair | 8.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_sc_v1__cl115da35f-3391247 | sle_sc_v1 | abstract_exact | 15.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t36-1172396 | slice_station__t36 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t49-1101976 | slice_station__t49 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t50__cl39451317-1123415 | slice_station__t50 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slice_station__t51-1348787 | slice_station__t51 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2543606 | slw_fe_v1 | tt_setup_repair_grt | 15.8 | repair_Violations best 6 last 24 rows 86 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-345438 | slw_fw_v1 | 5_2_route | 14.6 | drt_violations best 164951 last 164951 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cl16607c7a-4053792 | slw_hc2 | tt_setup_repair | 8.0 | repair_Violations best 4884 last 4884 rows 22 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc2__cla3497502__cldc737267-3871383 | slw_hc2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2623449 | slw_st_b_v1 | generate_abstract | 15.7 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1106830 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_1_floorplan | 0.3 | repair_Viol best 9696 last 9696 rows 643 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | otc-1327593-25972 | 1327593 | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3469433-30535 | 3469433 | signoff | 1.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | so_363303_ff_94604 | so_363303_ff_94604 | signoff | 0.7 |  | NO-DATA: empty log |  |
| epyc9 | so_363303_tt_94604 | so_363303_tt_94604 | signoff | 0.7 |  | NO-DATA: empty log |  |
| intel1 | dpkit-cbx_q10__cl94a12200_h-554421 | cbx_q10 | 5_2_route | 4.3 | drt_violations best 32465 last 32465 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1929478 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.5 | last meaningful line 1.3 h ago (70/95 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-1817143 | col_h10_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 133988 last 133988 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-1787443 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 139064 last 139064 rows 138 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2435655 | col_h9_r1__t1 | tt_setup_repair | 2.2 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2991586 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-133168 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1795633 | col_h9_r2__t1 | tt_setup_repair | 2.5 | repair_TNS best 42793.6 last 42793.6 rows 9 | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_c3x_C__t1-972631 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_iq_C__t1-2184542 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 2.3 | overflow best 0.617 last 0.7295 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-dsdv_slice_kv512_C__t1-2119964 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 2.4 | overflow best 0.6047 last 0.6047 rows 48 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v7-3516452 | kv3_pv_v7 | 3_4_place_resized | 1.7 | last meaningful line 0.2 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-serdes__t15__cla2127225-17035 | serdes__t15 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.6484 last 0.6484 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_fw_v1__cl9d029624-1144535 | sle_fw_v1 | 5_1_grt | 13.7 | last meaningful line 0.2 h ago (160/160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl05696ed1-1959611 | sle_hc0 | 5_2_route | 16.9 | drt_violations best 112687 last 112687 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-460611 | sle_hc2 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-716230 | sle_st_a_v1 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-2485754 | sle_stm_v1 | 5_2_route | 15.4 | drt_violations best 92899 last 92899 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-760455 | sle_stm_v1 | 5_2_route | 4.3 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t27-1769460 | slice_station__t27 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t52-3789341 | slice_station__t52 | abstract_exact | 14.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-603473 | slw_fe_v1 | 4_1_cts | 4.3 | last meaningful line 0.2 h ago (9102/9102 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-795807 | slw_st_a_v1 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__clf4365a62-540939 | slw_st_a_v2 | 5_2_route | 4.3 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-cbn_q01__clab6e67f2-3327436 | cbn_q01 | hat_gate_after_TT | 10.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2266118 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 2.5 h ago (70/110 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2255376 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 3.0 h ago (70/108 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2269104 | col_h10_r2__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 20.551 last 20.551 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2270089 | col_h9_r1__t1 | pregrt_ff_hold | 3.9 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2905121 | col_h9_r2__t1 | pregrt_ff_hold | 2.8 | repair_TNS best 101264 last 101264 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-3662875 | kv3_pv_v8 | hat_gate_before_TT | 12.4 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1658254 | kv3_sys_c | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (2991/2997 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-sle_fw_v1__clf58b4dfb-2042900 | sle_fw_v1 | 5_2_route | 14.0 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-345626 | sle_st_b_v1 | 5_1_grt | 9.3 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2783471 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 6.6 | last meaningful line 5.0 h ago (46/46 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-816491 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 4.5 | overflow best 0.2983 last 0.4892 rows 905 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1304175 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 2.3 | overflow best 0.1969 last 0.1969 rows 43 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2622556 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 6.6 | last meaningful line 4.8 h ago (45/45 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.2 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2656843 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 6.6 | last meaningful line 5.8 h ago (47/47 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3911446 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.5 | last meaningful line 0.8 h ago (48/48 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2646902 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.6 | last meaningful line 5.3 h ago (47/47 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5_att-834016 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.6 | overflow best 0.2947 last 0.3028 rows 91 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3518010 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 6.5 | last meaningful line 5.3 h ago (47/47 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1629669 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1625121 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.7 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1002302 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.9 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-1176519 | col_h10_r2__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-4078732 | col_h10_r2__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| intel1 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-126789 | col_h9_r1__t1 | pregrt_ff_hold | 4.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2195599 | col_h9_r2__t1 | tt_setup_repair | 2.3 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1865416 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-serdes__t2-736286 | serdes__t2 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-1156042 | cbn_q11 | tt_setup_repair | 1.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3390276 | col_h10_r2__t1 | 5_2_route | 14.3 | drt_violations best 4 last 4 rows 46 | before-window best 11873, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-985414 | slw_su_l1 | 5_2_route | 12.7 | drt_violations best 1 last 1 rows 53 | before-window best 54, window best 1 | PROGRESS: drt_violations improved 98.1 % in window |  |
| epyc2 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-206087 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 21 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-cbf_q00_s2-3758878 | cbf_q00_s2 | tt_setup_repair | 0.3 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3447402 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4070205 | col_h9_r1__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-3740086 | col_h9_r1__t1 | 4_1_cts | 0.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-3381101 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-4023327 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-470278 | col_h10_r1__t1 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-680849 | col_h10_r2__t1 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 85 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-729878 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-772559 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-3469483 | sle_st_a_v1 | 5_2_route | 16.9 | drt_violations best 1 last 1 rows 52 | before-window best 3, window best 1 | PROGRESS: drt_violations improved 66.7 % in window |  |
| epyc9 | dpkit-kv3_hg_v1p3__r838481cd7-1516756 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 2.8 | repair_Violations best 0 last 0 rows 46 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-569615 | sle_st_a_v2 | 5_2_route | 14.5 | drt_violations best 89 last 89 rows 32 | before-window best 132, window best 89 | PROGRESS: drt_violations improved 32.6 % in window |  |
| epyc9 | dpkit-slw_su_l1__clcc9d0155-2238445 | slw_su_l1 | 5_2_route | 13.2 | drt_violations best 3 last 3 rows 50 | before-window best 397, window best 3 | PROGRESS: drt_violations improved 99.2 % in window |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-451755 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_st_a_v1__cl67389ecd-2483051 | sle_st_a_v1 | 5_2_route | 15.4 | drt_violations best 1 last 1 rows 47 | before-window best 74061, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | STATUS | 14.5 | last meaningful line 5.4 h ago (9/9 lines) | PROGRESS: log still growing |  |

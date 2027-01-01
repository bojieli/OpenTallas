# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-31 17:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 8, 'NO-DATA': 9, 'PROGRESS': 4, 'PAUSED': 56}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3497827-11281 | 3497827 | wdef | 26.9 | last meaningful line 25.7 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (QC-CB decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 130.9 | last meaningful line 35.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 35.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | otc-3907792-19710 | 3907792 | mid | 19.0 | last meaningful line 13.3 h ago (479/479 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (QC-SIGN-A decides; neve |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3254270 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.5 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-1202181 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.5 | overflow best 0.2365 last 0.7866 rows 288 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | ot-rb-3866431-0-check | ot-rb-3866431-0-check | check | 0.9 | last meaningful line 0.1 h ago (21139/21139 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1745158-31639 | 1745158 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | otc-2178850-20879 | 2178850 | plant | 21.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-2346167-3541 | 2346167 | plant | 21.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-2671318-22797 | 2671318 | plant | 20.9 |  | NO-DATA: empty log |  |
| epyc10 | otc-3840841-5144 | 3840841 | dk | 16.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-530736-22890 | 530736 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-848318-11274 | 848318 | plant | 19.1 |  | NO-DATA: empty log |  |
| epyc10 | so_4084118_short_f0e85d5fc1 | so_4084118_short_f0e85d5fc1 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 238.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-4010799-4867 | 4010799 | plant | 24.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-4166474-2931 | 4166474 | plant | 28.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2013460 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 31.6 | repair_TNS best 14397.6 last 14397.6 rows 125 | YOUNG: current repair table younger than 2 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 238.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1211873-11784 | 1211873 | obs | 1.2 | last meaningful line 0.1 h ago (330/330 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-65040 | dsdv_slice_c1x_C__t3 | 5_2_route | 8.6 | drt_violations best 105038 last 105038 rows 2 | before-window best 381412, window best 105038 | PROGRESS: drt_violations improved 72.5 % in window |  |
| epyc10 | dpkit-kv3_hg_v1p2-2220730 | kv3_hg_v1p2 | 5_2_route | 6.5 | drt_violations best 141001 last 141001 rows 1 | before-window best 141001, window best 141001 | PROGRESS: drt_violations: active iteration at 73053 < best completed total 141001 (in-iter |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-2499976 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 6.2 | drt_violations best 122848 last 122848 rows 1 | before-window best 122848, window best 122848 | PROGRESS: drt_violations: active iteration at 61650 < best completed total 122848 (in-iter |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-3825297 | kv3_pc | 5_2_route | 29.5 | drt_violations best 21 last 35 rows 53 | before-window best 27, window best 21 | PROGRESS: drt_violations improved 22.2 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t1-2941729 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 26.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p3__r8c662a835-1227728 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 28.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p4-1031437 | kv3_hg_v1p4 | 3_4_place_resized | 28.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v3-1208283 | kv3_hg_v3 | 3_3_place_gp | 28.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl254f2e73__r8b421e514-541130 | kv3_pc | 5_2_route | 32.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3403137 | kv3_pc_v1 | 5_2_route | 29.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3501940 | kv3_pc_v1 | 5_2_route | 29.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | pregrt_ff_hold | 35.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 237.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 34.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1717195-18560 | 1717195 | plant | 31.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1729988-12764 | 1729988 | job | 34.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1985272-14841 | 1985272 | job | 34.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2092049-21782 | 2092049 | plant | 30.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2213557-7316 | 2213557 | plant | 30.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2299538-28382 | 2299538 | plant | 30.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2539124-10747 | 2539124 | plant | 30.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2664139-14429 | 2664139 | plant | 30.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3279932-16852 | 3279932 | deck | 25.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3309296-18462 | 3309296 | plant | 30.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3624453-8533 | 3624453 | sta_new | 44.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3669486-12762 | 3669486 | sta_new | 44.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-502229-454 | 502229 | plant | 32.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-635473 | dsdv_slice_c1x_C__t1 | 5_1_grt | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-184868 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 17.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-185311 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 17.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg-2984867 | kv3_hg | 6_1_fill | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-2545271 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 27.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2813500 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 27.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p5-2575239 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 27.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p6-2278165 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 27.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Eo-1827963 | kv3_hub_Eo | 2_4_floorplan_pdn | 28.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-505540 | kv3_pc | 1_2_yosys | 26.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3975739 | kv3_pc_v1 | 2_4_floorplan_pdn | 26.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-569125 | kv3_pc_v1 | 1_2_yosys | 26.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-349510 | kv3_pc_v1 | 2_1_floorplan | 26.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-114692 | kv3_pc_v1 | 2_1_floorplan | 26.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-583190 | kv3_pc_v1 | 2_1_floorplan | 26.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v1n-3009307 | kv3_pv_v1n | 3_3_place_gp | 21.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1299968 | serdes__t4 | 3_1_place_gp_skip_io | 25.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3076190-21833 | 3076190 | apply | 10.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-3 | s81col-c3-pv74ebbc00-1219055 | route | 27.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 38.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 140.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1384072-7926 | 1384072 | plant | 28.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-483778-17660 | 483778 | plant | 17.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | acl-1840736 | acl | s2close.queue | 35.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 35.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1408340-7688 | 1408340 | deck | 9.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1521413-24391 | 1521413 | obs | 21.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2076839-5687 | 2076839 | deck | 25.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2382534-8907 | 2382534 | deck | 20.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-51468-30400 | 51468 | deck | 7.3 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-1272805 | dsdv_slice_c1x_C__t8 | 5_1_grt | 17.2 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-22729 | dsdv_slice_c1x_C__t8 | 4_1_cts | 24.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | otc-3326008-13165 | 3326008 | deck | 4.0 |  | PAUSED: Docker reports the container paused |  |

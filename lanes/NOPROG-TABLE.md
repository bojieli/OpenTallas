# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-31 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 4, 'NO-DATA': 6, 'PROGRESS': 4, 'PAUSED': 56}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 136.2 | last meaningful line 36.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 36.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | otc-3907792-19710 | 3907792 | mid | 24.3 | last meaningful line 18.6 h ago (479/479 lines) | NO-PROGRESS: no new non-iteration log line for 18.6 h | REPORT-ONLY: lane-own kit (QC-SIGN-A decides; neve |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2013460 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 36.8 | repair_TNS best 2240.23 last 2240.23 rows 779 | before-window best 2256.39, window best 2240.23 | NO-PROGRESS: repair_TNS best 2240.23 vs 2256.39 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (RD-APPLY-LEP decides; n |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-65040 | dsdv_slice_c1x_C__t3 | 6_report | 13.8 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2178850-20879 | 2178850 | plant | 26.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-2346167-3541 | 2346167 | plant | 26.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-2671318-22797 | 2671318 | plant | 26.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3744617-31579 | 3744617 | deck | 2.2 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | otc-848318-11274 | 848318 | plant | 24.3 |  | NO-DATA: empty log |  |
| epyc10 | s81unr-lepw2r | s81unr-lepw2r | mem | 2.2 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-4010799-4867 | 4010799 | plant | 29.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-4166474-2931 | 4166474 | plant | 33.2 |  | NO-DATA: empty log |  |
| intel3 | otc-3627146-27953 | 3627146 | deck | 3.1 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p2-2220730 | kv3_hg_v1p2 | 5_2_route | 11.7 | drt_violations best 80 last 90 rows 39 | before-window best 141001, window best 80 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-2499976 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 11.5 | drt_violations best 81 last 101 rows 43 | before-window best 122848, window best 81 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-3825297 | kv3_pc | 5_2_route | 34.8 | drt_violations best 21 last 24 rows 61 | before-window best 21, window best 22 | PROGRESS: drt_violations: active iteration at 19 < best completed total 21 (in-iteration D |  |
| epyc10 | otc-3840841-5144 | 3840841 | deck | 21.8 | last meaningful line 0.6 h ago (778/778 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t1-2941729 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 31.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p3__r8c662a835-1227728 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 33.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p4-1031437 | kv3_hg_v1p4 | 3_4_place_resized | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v3-1208283 | kv3_hg_v3 | 3_3_place_gp | 33.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl254f2e73__r8b421e514-541130 | kv3_pc | 5_2_route | 37.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3403137 | kv3_pc_v1 | 5_2_route | 35.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3501940 | kv3_pc_v1 | 5_2_route | 35.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | pregrt_ff_hold | 40.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 243.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 39.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1717195-18560 | 1717195 | plant | 36.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1729988-12764 | 1729988 | job | 39.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1985272-14841 | 1985272 | job | 39.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2092049-21782 | 2092049 | plant | 36.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2213557-7316 | 2213557 | plant | 36.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2299538-28382 | 2299538 | plant | 36.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2539124-10747 | 2539124 | plant | 35.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2664139-14429 | 2664139 | plant | 35.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3279932-16852 | 3279932 | deck | 30.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3309296-18462 | 3309296 | plant | 35.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3624453-8533 | 3624453 | beol_in | 49.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3669486-12762 | 3669486 | sta_new | 49.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-502229-454 | 502229 | plant | 37.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-635473 | dsdv_slice_c1x_C__t1 | 5_1_grt | 21.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-184868 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-185311 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 22.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg-2984867 | kv3_hg | 6_1_fill | 26.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-2545271 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 33.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2813500 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 32.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p5-2575239 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 32.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p6-2278165 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 33.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Eo-1827963 | kv3_hub_Eo | 2_4_floorplan_pdn | 33.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-505540 | kv3_pc | 1_2_yosys | 31.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3975739 | kv3_pc_v1 | 2_4_floorplan_pdn | 32.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-569125 | kv3_pc_v1 | 1_2_yosys | 31.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-349510 | kv3_pc_v1 | 2_1_floorplan | 31.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-114692 | kv3_pc_v1 | 2_1_floorplan | 31.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-583190 | kv3_pc_v1 | 2_1_floorplan | 31.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v1n-3009307 | kv3_pv_v1n | 3_3_place_gp | 26.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1299968 | serdes__t4 | 3_1_place_gp_skip_io | 31.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3076190-21833 | 3076190 | apply | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-3 | s81col-c3-pv74ebbc00-1219055 | route | 32.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 43.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 145.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1384072-7926 | 1384072 | plant | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-483778-17660 | 483778 | plant | 22.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | acl-1840736 | acl | s2close.queue | 40.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 40.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1408340-7688 | 1408340 | deck | 15.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1521413-24391 | 1521413 | obs | 26.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2076839-5687 | 2076839 | deck | 30.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2382534-8907 | 2382534 | deck | 25.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-51468-30400 | 51468 | deck | 12.6 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-1272805 | dsdv_slice_c1x_C__t8 | 5_1_grt | 22.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-22729 | dsdv_slice_c1x_C__t8 | 4_1_cts | 29.7 |  | PAUSED: Docker reports the container paused |  |
| intel3 | otc-3326008-13165 | 3326008 | deck | 9.3 |  | PAUSED: Docker reports the container paused |  |

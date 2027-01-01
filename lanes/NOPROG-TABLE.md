# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2027-01-01 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'NO-DATA': 8, 'YOUNG': 4, 'PROGRESS': 4, 'PAUSED': 56}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 138.2 | last meaningful line 36.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 36.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | otc-3907792-19710 | 3907792 | mid | 26.3 | last meaningful line 20.6 h ago (479/479 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (QC-SIGN-A decides; neve |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-65040 | dsdv_slice_c1x_C__t3 | kit_views | 15.8 |  | NO-DATA: empty log |  |
| epyc10 | otc-1820304-28340 | 1820304 | deck | 1.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-2178850-20879 | 2178850 | plant | 28.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-2346167-3541 | 2346167 | plant | 28.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-2671318-22797 | 2671318 | plant | 28.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3359456-30454 | 3359456 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-848318-11274 | 848318 | plant | 26.3 |  | NO-DATA: empty log |  |
| epyc10 | s81unr-lepw2r | s81unr-lepw2r | mem | 4.2 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | otc-4010799-4867 | 4010799 | plant | 31.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-4166474-2931 | 4166474 | plant | 35.2 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2013460 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 38.8 | repair_TNS best 135986 last 135986 rows 434 | YOUNG: current repair table younger than 2 h |  |
| intel3 | otc-1900973-26840 | 1900973 | deck | 1.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p2-2220730 | kv3_hg_v1p2 | 5_2_route | 13.7 | drt_violations best 80 last 102 rows 47 | before-window best 141001, window best 80 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-2499976 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 13.5 | drt_violations best 78 last 120 rows 56 | before-window best 122848, window best 78 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-3825297 | kv3_pc | 5_2_route | 36.8 | drt_violations best 15 last 15 rows 63 | before-window best 21, window best 15 | PROGRESS: drt_violations improved 28.6 % in window |  |
| epyc10 | otc-3840841-5144 | 3840841 | deck | 23.8 | last meaningful line 1.0 h ago (835/835 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t1-2941729 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 33.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p3__r8c662a835-1227728 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 35.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p4-1031437 | kv3_hg_v1p4 | 3_4_place_resized | 35.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v3-1208283 | kv3_hg_v3 | 3_3_place_gp | 35.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl254f2e73__r8b421e514-541130 | kv3_pc | 5_2_route | 39.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3403137 | kv3_pc_v1 | 5_2_route | 37.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3501940 | kv3_pc_v1 | 5_2_route | 37.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | pregrt_ff_hold | 42.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 245.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 41.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1717195-18560 | 1717195 | plant | 38.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1729988-12764 | 1729988 | job | 41.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1985272-14841 | 1985272 | job | 41.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2092049-21782 | 2092049 | plant | 38.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2213557-7316 | 2213557 | plant | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2299538-28382 | 2299538 | plant | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2539124-10747 | 2539124 | plant | 37.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2664139-14429 | 2664139 | plant | 37.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3279932-16852 | 3279932 | deck | 32.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3309296-18462 | 3309296 | plant | 37.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3624453-8533 | 3624453 | sta_new | 51.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3669486-12762 | 3669486 | sta_new | 51.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-502229-454 | 502229 | plant | 39.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-635473 | dsdv_slice_c1x_C__t1 | 5_1_grt | 23.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-184868 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-185311 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg-2984867 | kv3_hg | 6_1_fill | 28.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-2545271 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 35.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2813500 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 34.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p5-2575239 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 34.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p6-2278165 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 35.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Eo-1827963 | kv3_hub_Eo | 2_4_floorplan_pdn | 35.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-505540 | kv3_pc | 1_2_yosys | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3975739 | kv3_pc_v1 | 2_4_floorplan_pdn | 34.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-569125 | kv3_pc_v1 | 1_2_yosys | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-349510 | kv3_pc_v1 | 2_1_floorplan | 33.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-114692 | kv3_pc_v1 | 2_1_floorplan | 33.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-583190 | kv3_pc_v1 | 2_1_floorplan | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v1n-3009307 | kv3_pv_v1n | 3_3_place_gp | 28.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1299968 | serdes__t4 | 3_1_place_gp_skip_io | 33.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3076190-21833 | 3076190 | apply | 17.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-3 | s81col-c3-pv74ebbc00-1219055 | route | 34.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 45.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 147.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1384072-7926 | 1384072 | plant | 35.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-483778-17660 | 483778 | plant | 24.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | acl-1840736 | acl | s2close.queue | 42.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 42.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1408340-7688 | 1408340 | deck | 17.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1521413-24391 | 1521413 | obs | 28.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2076839-5687 | 2076839 | deck | 32.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2382534-8907 | 2382534 | deck | 27.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-51468-30400 | 51468 | deck | 14.6 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-1272805 | dsdv_slice_c1x_C__t8 | 5_1_grt | 24.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-22729 | dsdv_slice_c1x_C__t8 | 4_1_cts | 31.7 |  | PAUSED: Docker reports the container paused |  |
| intel3 | otc-3326008-13165 | 3326008 | deck | 11.3 |  | PAUSED: Docker reports the container paused |  |

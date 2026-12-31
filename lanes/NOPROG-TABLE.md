# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-31 15:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'YOUNG': 9, 'NO-DATA': 12, 'PROGRESS': 4, 'PAUSED': 56}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3497827-11281 | 3497827 | run | 24.9 | last meaningful line 12.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (rt-data decides; never  |
| epyc13 | otc-235702-17672 | 235702 | drc | 128.9 | last meaningful line 35.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 35.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3254270 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.5 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-1202181 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.5 | overflow best 0.2365 last 0.7866 rows 288 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p2-2220730 | kv3_hg_v1p2 | 5_2_route | 4.5 | drt_violations best 141001 last 141001 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-2499976 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 4.2 | drt_violations best 122848 last 122848 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | otc-1039976-21928 | 1039976 | plant | 1.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-11767-15705 | 11767 | deck | 2.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-1286134-23819 | 1286134 | plant | 1.4 |  | NO-DATA: empty log |  |
| epyc10 | otc-1745158-31639 | 1745158 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1763538-1331 | 1763538 | plant | 1.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-2178850-20879 | 2178850 | plant | 19.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-2346167-3541 | 2346167 | plant | 19.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-2671318-22797 | 2671318 | plant | 18.9 |  | NO-DATA: empty log |  |
| epyc10 | otc-3840841-5144 | 3840841 | dk | 14.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-848318-11274 | 848318 | plant | 17.1 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t74-2189055 | s2eco-dp_ot_s81sl_leaf__t74 | route | 0.6 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | s81unr-lepw2r | s81unr-lepw2r | route | 0.6 | last meaningful line 0.0 h ago (2328/2328 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 236.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-4010799-4867 | 4010799 | plant | 22.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-4166474-2931 | 4166474 | plant | 26.0 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 236.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3555894-1-probe | ot-rb-3555894-1-probe | probe | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-65040 | dsdv_slice_c1x_C__t3 | 5_2_route | 6.6 | drt_violations best 381412 last 381412 rows 1 | before-window best 381412, window best 381412 | PROGRESS: drt_violations: active iteration at 159572 < best completed total 381412 (in-ite |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-3825297 | kv3_pc | 5_2_route | 27.5 | drt_violations best 21 last 35 rows 53 | before-window best 33, window best 21 | PROGRESS: drt_violations improved 36.4 % in window |  |
| epyc9 | otc-3907792-19710 | 3907792 | mid | 17.0 | last meaningful line 11.3 h ago (479/479 lines) | PROGRESS: computing (1 cores), quiet 11.33 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-2013460 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 29.6 | repair_TNS best 399154 last 399154 rows 1288 | before-window best 1.0317e+06, window best 399154 | PROGRESS: repair_TNS improved 61.3 % in window |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t1-2941729 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 24.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p3__r8c662a835-1227728 | kv3_hg_v1p3__r8c662a835 | 3_3_place_gp | 26.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v1p4-1031437 | kv3_hg_v1p4 | 3_4_place_resized | 26.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_hg_v3-1208283 | kv3_hg_v3 | 3_3_place_gp | 26.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl254f2e73__r8b421e514-541130 | kv3_pc | 5_2_route | 30.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3403137 | kv3_pc_v1 | 5_2_route | 27.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-3501940 | kv3_pc_v1 | 5_2_route | 27.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pv_v8e-515106 | kv3_pv_v8e | pregrt_ff_hold | 33.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 235.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1392822-22611 | 1392822 | plant | 32.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1717195-18560 | 1717195 | plant | 29.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1729988-12764 | 1729988 | job | 32.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1985272-14841 | 1985272 | job | 32.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2092049-21782 | 2092049 | plant | 28.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2213557-7316 | 2213557 | plant | 28.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2299538-28382 | 2299538 | plant | 28.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2539124-10747 | 2539124 | plant | 28.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2664139-14429 | 2664139 | plant | 28.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3279932-16852 | 3279932 | deck | 23.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3309296-18462 | 3309296 | plant | 28.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3624453-8533 | 3624453 | beol_in | 42.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3669486-12762 | 3669486 | sta_new | 42.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-502229-454 | 502229 | plant | 30.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-635473 | dsdv_slice_c1x_C__t1 | 5_1_grt | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-184868 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 15.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-185311 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 15.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg-2984867 | kv3_hg | 6_1_fill | 19.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-2545271 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 25.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1__r8dffc461a-2813500 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 25.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p5-2575239 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 25.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hg_v1p6-2278165 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 25.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Eo-1827963 | kv3_hub_Eo | 2_4_floorplan_pdn | 26.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-505540 | kv3_pc | 1_2_yosys | 24.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3975739 | kv3_pc_v1 | 2_4_floorplan_pdn | 24.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-569125 | kv3_pc_v1 | 1_2_yosys | 24.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-349510 | kv3_pc_v1 | 2_1_floorplan | 24.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-114692 | kv3_pc_v1 | 2_1_floorplan | 24.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-583190 | kv3_pc_v1 | 2_1_floorplan | 24.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v1n-3009307 | kv3_pv_v1n | 3_3_place_gp | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-serdes__t4-1299968 | serdes__t4 | 3_1_place_gp_skip_io | 23.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3076190-21833 | 3076190 | apply | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81col-c3-pv74ebbc00-1219055-3 | s81col-c3-pv74ebbc00-1219055 | route | 25.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3367049 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 36.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 138.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1384072-7926 | 1384072 | plant | 26.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-483778-17660 | 483778 | plant | 15.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | acl-1840736 | acl | s2close.queue | 33.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-2480972 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 33.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1408340-7688 | 1408340 | deck | 7.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1521413-24391 | 1521413 | obs | 19.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2076839-5687 | 2076839 | deck | 23.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2382534-8907 | 2382534 | deck | 18.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-51468-30400 | 51468 | deck | 5.3 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-1272805 | dsdv_slice_c1x_C__t8 | 5_1_grt | 15.2 |  | PAUSED: Docker reports the container paused |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t8-22729 | dsdv_slice_c1x_C__t8 | 4_1_cts | 22.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | otc-3326008-13165 | 3326008 | deck | 2.0 |  | PAUSED: Docker reports the container paused |  |

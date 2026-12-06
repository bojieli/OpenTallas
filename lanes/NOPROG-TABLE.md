# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 343, 'NO-DATA': 23, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 13.3 | last meaningful line 11.8 h ago (56/448 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 9.1 | last meaningful line 7.5 h ago (56/405 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 6.4 | drt_violations best 291007 last 291007 rows 1 | before-window best 291007, window best 291007 | NO-PROGRESS: drt_violations best 291007 vs 291007 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX3-LEAFREP decides; |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 4.6 | drt_violations best 2478 last 2478 rows 6 | R5 iteration 5 report: 2351 of 2478 markers inside one 100 um box at x200 y5 | DRT-BOX-STALL: iteration 5 report: 2351 of 2478 markers inside one 100 um box at x200 y550 (> 1 | REPORTED (cancel next pass) |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 4.9 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 5.0 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t5_3 | codex2-headdie-route-t5_3 | drt | 0.4 | last meaningful line 0.0 h ago (562/562 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_7 | codex2-headdie-route-t5_7 | drt | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_10 | codex2-headdie-route-t6_10 | drt | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_14 | codex2-headdie-route-t6_14 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_1 | codex2-headdie-route-t7_1 | drt | 0.6 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_17 | codex2-headdie-route-t7_17 | drt | 0.4 | last meaningful line 0.0 h ago (484/484 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_20 | codex2-headdie-route-t7_20 | drt | 0.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_22 | codex2-headdie-route-t7_22 | drt | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_24 | codex2-headdie-route-t7_24 | drt | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_5 | codex2-headdie-route-t7_5 | drt | 0.2 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_9 | codex2-headdie-route-t7_9 | drt | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t8_12 | codex2-headdie-route-t8_12 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex3-drt-ubuntu-784536 | codex3-drt-ubuntu | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex3-drt-ubuntu-785365 | codex3-drt-ubuntu | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-2618218 | cbn_q01 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 13.8 | last meaningful line 0.8 h ago (278/278 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v6-3339294 | kv3_hgi_v6 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9385 last 0.9385 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3691607 | kv3_pc | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.2 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.8 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2380182 | kv3_pc_v1 | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2703103 | kv3_pc_v1 | 3_3_place_gp | 1.9 | overflow best 0.3341 last 0.3341 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v12-2428685 | kv3_pv_v12 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.5451 last 0.5451 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2450694 | kv3_pv_v4n | 3_1_place_gp_skip_io | 2.0 | overflow best 0.46 last 0.46 rows 31 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7-2320815 | kv3_pv_v7 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.6487 last 0.6487 rows 23 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_2_route | 6.1 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-1717485 | ot_s81sl_leaf__t15 | 3_3_place_gp | 2.5 | overflow best 0.3116 last 0.3116 rows 57 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t21-689463 | ot_s81sl_leaf__t21 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7715 last 0.8135 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2340087 | ot_s81sl_leaf__t22 | 3_3_place_gp | 2.1 | last meaningful line 0.2 h ago (379/379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3716611 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1525558 | ot_s81sl_leaf__t34 | 3_3_place_gp | 2.7 | overflow best 0.3143 last 0.5881 rows 41 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-3715919 | ot_s81sl_leaf__t37 | 3_3_place_gp | 1.3 | overflow best 0.6642 last 0.6715 rows 9 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t4-1332958 | ot_s81sl_leaf__t4 | 3_3_place_gp | 2.8 | overflow best 0.3141 last 0.3141 rows 38 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3797889 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-3523740 | ot_s81sl_leaf__t42 | 3_3_place_gp | 1.4 | overflow best 0.3225 last 0.5955 rows 42 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-1650213 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.5 | overflow best 0.3207 last 0.3649 rows 58 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl501e5681-4001693 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.2 | overflow best 0.6739 last 0.6815 rows 16 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 3_3_place_gp | 2.5 | overflow best 0.3007 last 0.58 rows 42 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-85861 | ot_s81sl_leaf__t6 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8414 last 0.8456 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 11.9 | last meaningful line 0.7 h ago (284/285 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 6.6 | overflow best 0.3027 last 0.6256 rows 230 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-1790019 | ot_s81sl_leaf__t73 | 3_3_place_gp | 2.4 | overflow best 0.595 last 0.595 rows 2 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 14.7 | last meaningful line 0.7 h ago (280/281 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | tt_setup_repair_grt | 19.1 | repair_Violations best 63 last 781 rows 41 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (398/398 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-815543 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t5-781636 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.5 | last meaningful line -0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 14.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 6.1 | last meaningful line 3.5 h ago (1217/1224 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | otc-1195438-30800 | 1195438 | drt | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | macros_only_2 | 5.8 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | macros_only_2 | 5.8 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1521988-9467 | 1521988 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1706141-28202 | 1706141 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 1.9 | last meaningful line 0.7 h ago (159/159 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-403949-25674 | 403949 | generate_abstract | 0.8 | last meaningful line 0.5 h ago (82/82 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-594267-31131 | 594267 | drt | 0.7 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-937726-21066 | 937726 | drt | 0.5 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1227133_pg_84210 | so_1227133_pg_84210 | pg_check | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 4.4 | last meaningful line 4.3 h ago (10/10 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 5.5 | last meaningful line 5.3 h ago (10/10 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-sle-hc0--cl929603c0--cl4baa7c9c--pv1c2f9baa--pv48712631-dump-3056673 | sle-hc0--cl929603c0--cl4baa7c9c--pv1c2f9baa--pv48712631-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-2945928 | cbf_q00_s2 | 5_1_grt | 1.7 | last meaningful line 1.2 h ago (269/1279 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2436623 | cbn_q00 | 3_3_place_gp | 1.8 | overflow best 0.1887 last 0.192 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-496876 | cbn_q00 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | generate_abstract | 10.6 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 6_report | 4.5 | last meaningful line 0.1 h ago (155/155 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1530550 | cbx_q10 | 3_5_place_dp | 2.1 | last meaningful line -0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1091692 | dsdv_slice_iq_C__t1 | 1_2_yosys | 0.6 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-2071249 | dsdv_slice_kv512_C__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-1766986 | dsdv_slice_lepe_nh_mus_LP__t1 | 1_synth | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_LP__t2-402683 | dsdv_slice_lepw_mus_LP__t2 | 2_3_floorplan_tapcell | 1.0 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-2343407 | eng__t1 | 2_1_floorplan | 0.3 | last meaningful line -0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_mesh_e-2667953 | hd_mesh_e | 5_2_route | 0.2 | drt_violations best 590 last 590 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_st_n3_transit-3618202 | hd_st_n3_transit | 5_2_route | 1.4 | drt_violations best 1207 last 1207 rows 2 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 13.6 | repair_TNS best 1.40402e+06 last 1.40402e+06 rows 1771 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi-2331584 | kv3_hgi | 2_1_floorplan | 0.3 | repair_Viol best 1094 last 1094 rows 676 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3167857 | kv3_hub_Eo | 3_5_place_dp | 3.2 | last meaningful line -0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-285551 | kv3_pc | 2_2_floorplan_macro | 1.0 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-4194171 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line -0.0 h ago (1353/1353 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-197675 | kv3_pc_v1 | 2_1_floorplan | 1.1 | last meaningful line -0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-285170 | kv3_pc_v1 | 2_1_floorplan | 1.0 | repair_Viol best 8510 last 8510 rows 856 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v3-3623586 | kv3_pc_v3 | 3_3_place_gp | 2.9 | overflow best 0.5805 last 0.5805 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-kv3_pv_v1-2870360 | kv3_pv_v1 | rtl_lint | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v12e-2083341 | kv3_pv_v12e | selrange | 0.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-2236158 | kv3_pv_v1n | rtl_lint | 0.3 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3e-2624575 | kv3_pv_v3e | rtl_lint | 0.2 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4-283963 | kv3_pv_v4 | 2_2_floorplan_macro | 1.0 | last meaningful line 0.1 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1767900 | kv3_pv_v4ne | selrange | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-2111460 | ot_s81sl_kv_leaf__t1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t5-1858963 | ot_s81sl_kv_leaf__t5 | 2_1_floorplan | 0.4 | last meaningful line -0.0 h ago (103/103 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-2396932 | ot_s81sl_leaf__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (313/313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-2130751 | ot_s81sl_leaf__t2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-2196026 | ot_s81sl_leaf__t23 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-2122044 | ot_s81sl_leaf__t3 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-1847069 | ot_s81sl_leaf__t36 | 1_synth | 0.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t43-1744071 | ot_s81sl_leaf__t43 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t45-2374497 | ot_s81sl_leaf__t45 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t52-2226628 | ot_s81sl_leaf__t52 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (298/298 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-2237927 | ot_s81sl_leaf__t55 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2149897 | ot_s81sl_leaf__t57 | 1_synth | 0.3 | last meaningful line -0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-2065026 | ot_s81sl_leaf__t62 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-2124868 | ot_s81sl_leaf__t65 | 1_synth | 0.3 | last meaningful line -0.0 h ago (39/39 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-1995689 | ot_s81sl_leaf__t67 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (325/325 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-1791241 | ot_s81sl_leaf__t71 | 2_1_floorplan | 0.4 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-2211782 | ot_s81sl_leaf__t72 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (309/309 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2072123 | ot_s81sl_leaf__t8 | 1_2_yosys | 0.3 | last meaningful line -0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | postcts_gate_TT | 10.6 | last meaningful line 0.7 h ago (99005/99005 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2665490 | sle_hc2 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_c-143466 | sle_su_c | 2_2_floorplan_macro | 1.2 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 5_1_grt | 9.8 | last meaningful line 0.5 h ago (1633/1670 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | eco2-base-3348973 | eco2-base | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2019637-0-digest | ot-rb-2019637-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1031672-26625 | 1031672 | parent | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1217061-27190 | 1217061 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1448082-22142 | 1448082 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1553295-24194 | 1553295 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.0996 last 0.0996 rows 48 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | macros_only_0 | 4.4 | last meaningful line -0.0 h ago (188/188 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | macros_only_1 | 4.4 | last meaningful line -0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | macros_only_0 | 4.4 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | macros_only_0 | 4.4 | last meaningful line -0.0 h ago (1325/1325 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 14.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1689222-26697 | 1689222 | drt | 0.4 | last meaningful line 0.2 h ago (231/231 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1689697-8585 | 1689697 | drt | 0.4 | last meaningful line 0.1 h ago (229/229 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1690294-14031 | 1690294 | drt | 0.4 | last meaningful line 0.2 h ago (229/229 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1695891-31366 | 1695891 | drt | 0.4 | last meaningful line 0.3 h ago (238/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1856207-18003 | 1856207 | parent | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1891793-31338 | 1891793 | parent | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2086199-240 | 2086199 | parent | 0.3 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2112978-8396 | 2112978 | parent | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-227647-29276 | 227647 | deck_pin | 1.0 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2418480-30016 | 2418480 | fresh | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2489885-10242 | 2489885 | deck_pin | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2572113-3478 | 2572113 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2644020-1449 | 2644020 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 5.3 | last meaningful line 5.3 h ago (1/1 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-2966524-6657 | 2966524 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3077835-22579 | 3077835 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3105817-3337 | 3105817 | 5_3_fillcell | 0.0 | last meaningful line -0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3385814-14384 | 3385814 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3562232-17829 | 3562232 | parent | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-3572776-26282 | 3572776 | merged.clip | 1.4 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4006488-1531 | 4006488 | parent | 1.3 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-4006863-769 | 4006863 | parent | 1.3 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-4036219-24892 | 4036219 | parent | 1.3 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-4058151-19188 | 4058151 | gen_lint_yosys | 1.2 | last meaningful line 0.7 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | deck_pin | 5.2 | last meaningful line 5.2 h ago (1/1 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 5.1 | last meaningful line 4.2 h ago (248/249 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-560787-10581 | 560787 | parent | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-604892-29537 | 604892 | 2_2_floorplan_macro | 0.8 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | deck_pin | 5.1 | last meaningful line 5.1 h ago (1/1 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | run | 5.1 | last meaningful line 5.1 h ago (1/1 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | macros_only_1 | 5.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 7.4 | drt_violations best 9.27811e+06 last 9.27811e+06 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | tiles_regionwide_shifted_tiles_plan | tiles_regionwide_shifted_tiles_plan | plan | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 10.8 | last meaningful line 0.5 h ago (285/286 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2553290 | cbf_q01_s2 | 5_1_grt | 1.9 | last meaningful line 0.6 h ago (157/157 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-9043 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-702842 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1803137 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_LP__t2-551553 | dsdv_slice_lepe_mu_LP__t2 | 3_5_place_dp | 2.5 | last meaningful line -0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 11.5 | last meaningful line -0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | pregrt_ff_hold | 14.3 | last meaningful line -0.0 h ago (1218/1218 lines) | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2560574 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8305 last 0.8933 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 9.9 | last meaningful line -0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | merged_gds_drc | 6.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | merged_gds_drc | 6.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | merged_gds_drc | 6.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3121916 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 1.7 | overflow best 0.3271 last 0.4383 rows 42 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 3.6 | overflow best 0.2982 last 0.6081 rows 232 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-1557600 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (4593/4593 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t10-3193564 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.7 | last meaningful line 0.8 h ago (137/137 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_3_place_gp | 3.3 | overflow best 0.2144 last 0.2171 rows 179 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-3166804 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.7 | overflow best 0.6233 last 0.6233 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-3792482 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.5 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 3.5 | overflow best 0.3101 last 0.5284 rows 155 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-53127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 1.4 | overflow best 0.4264 last 0.4381 rows 31 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3312403 | ot_s81sl_leaf__t25 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t26-3234769 | ot_s81sl_leaf__t26 | 3_3_place_gp | 1.7 | overflow best 0.316 last 0.6016 rows 47 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-3475644 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.6 | overflow best 0.3916 last 0.3916 rows 35 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t39-1379118 | ot_s81sl_leaf__t39 | 3_3_place_gp | 1.0 | overflow best 0.6304 last 0.6304 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t41-3116002 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.7 | overflow best 0.6459 last 0.6459 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 3.4 | overflow best 0.308 last 0.4766 rows 158 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3118675 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.7 | overflow best 0.313 last 0.5718 rows 56 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t59-2291998 | ot_s81sl_leaf__t59 | 3_3_place_gp | 0.7 | last meaningful line 0.1 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-770239 | ot_s81sl_leaf__t61 | 3_3_place_gp | 1.2 | last meaningful line 0.2 h ago (234/234 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t69-3377685 | ot_s81sl_leaf__t69 | 3_3_place_gp | 1.6 | overflow best 0.3111 last 0.5603 rows 77 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3528791 | serdes__t15 | 1_2_yosys | 0.4 | last meaningful line 0.2 h ago (345/345 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t3-3791505 | serdes__t3 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (354/354 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 10.9 | repair_Remaining best 225021 last 225021 rows 219 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | hat_gate_before_TT | 11.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 10.1 | last meaningful line 0.2 h ago (156/156 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_2_route | 11.6 | last meaningful line 0.2 h ago (141/141 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 11.1 | last meaningful line 2.5 h ago (286/287 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 11.1 | repair_Remaining best 222883 last 222883 rows 233 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 11.1 | last meaningful line 1.8 h ago (158/158 lines) | YOUNG: evidence 3.2 h < 6 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 9.7 | last meaningful line 0.0 h ago (267/269 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_4_floorplan_pdn | 1.5 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-4005581 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.9777 last 0.9799 rows 8 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3421688 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.6 | last meaningful line -0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1318045 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-344838 | svc_lo_dsdv_svc_rs__t4 | 2_1_floorplan | 1.3 | repair_Viol best 4032 last 4032 rows 66 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-516625 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 1.2 | repair_Viol best 4167 last 4167 rows 69 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1712808 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.9 | last meaningful line 0.3 h ago (715/715 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 5_1_grt | 6.4 | repair_TNS best 106449 last 106449 rows 48 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 3.9 | last meaningful line 3.8 h ago (90/90 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 5.9 | last meaningful line 5.8 h ago (90/90 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1466629-29291 | 1466629 | drt | 1.0 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1711776-24857 | 1711776 | gen_lint_yosys | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-2058576-24861 | 2058576 | drt | 0.8 | last meaningful line 0.0 h ago (569/569 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 3.5 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-2488267-6167 | 2488267 | drt | 0.7 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2505660-5916 | 2505660 | drt | 0.7 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2517799-18572 | 2517799 | drt | 1.9 | last meaningful line 0.0 h ago (882/882 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2523073-16655 | 2523073 | drt | 1.9 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2525459-6742 | 2525459 | pinscan | 1.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2542448-19369 | 2542448 | drt | 0.7 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 3.3 | last meaningful line 0.2 h ago (571/571 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 3.3 | last meaningful line 0.1 h ago (764/764 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-268360-9413 | 268360 | drt | 0.1 | last meaningful line -0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2719565-30012 | 2719565 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (181/181 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2862455-18974 | 2862455 | drt | 0.6 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2952395-3302 | 2952395 | drt | 0.6 | last meaningful line 0.1 h ago (224/224 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2953045-5811 | 2953045 | drt | 0.6 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 3.2 | last meaningful line 1.0 h ago (203/205 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-327929-14438 | 327929 | full_fresh | 0.1 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 3.1 | last meaningful line 0.1 h ago (535/535 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 3.1 | last meaningful line 0.1 h ago (734/734 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-3529033-16812 | 3529033 | drt | 0.4 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3825022-18258 | 3825022 | gen_lint_yosys | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 2.6 | last meaningful line 0.1 h ago (518/518 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-3862906-4810 | 3862906 | drt | 0.3 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3941431-14975 | 3941431 | resume.otrun | 2.9 | last meaningful line 2.8 h ago (15/15 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-4030873-5225 | 4030873 | drt | 0.3 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-558246-16250 | 558246 | drt | 0.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 4.3 | last meaningful line 0.0 h ago (1215/1215 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 4.3 | last meaningful line 0.2 h ago (740/740 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-623314-17980 | 623314 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-625423-149 | 625423 | drt | 0.0 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-666996-21925 | 666996 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-838246-14590 | 838246 | drt | 2.4 | last meaningful line -0.0 h ago (901/901 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-849948-25002 | 849948 | drt | 2.4 | last meaningful line -0.0 h ago (1143/1143 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-854116-20664 | 854116 | drt | 2.4 | last meaningful line 0.2 h ago (558/558 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-854384-22731 | 854384 | drt | 2.4 | last meaningful line 0.1 h ago (525/525 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 2.4 | last meaningful line 0.2 h ago (520/520 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 2.4 | last meaningful line 0.2 h ago (521/521 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | so_626714_ff_60810 | so_626714_ff_60810 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_626714_tt_60810 | so_626714_tt_60810 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-cbf_q01_s2-3730661 | cbf_q01_s2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 1.7 | last meaningful line 0.7 h ago (279/280 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (1274/1275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | 5_2_route | 1.7 | last meaningful line 0.2 h ago (1273/1273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-1776410 | coll_ft | 5_2_route | 1.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_s-1496904 | coll_s | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1565148 | kv3_hg_v1__r889141819 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.2859 last 0.2859 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-1615608 | kv3_hg_v1__r88f4bfb40 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.1735 last 0.1735 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1338376 | kv3_hgi_v2 | 3_3_place_gp | 1.4 | overflow best 0.1507 last 0.2101 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 3_3_place_gp | 3.5 | overflow best 0.0977 last 0.1228 rows 168 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-348625 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.8286 last 0.8764 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-171288 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8289 last 0.8385 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-4101217 | ot_s81sl_leaf__t10 | 5_1_grt | 2.0 | last meaningful line 0.8 h ago (275/1284 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.8 | overflow best 0.3048 last 0.6576 rows 182 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 4.3 | overflow best 0.3008 last 0.3074 rows 171 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 4.4 | overflow best 0.3015 last 0.5901 rows 338 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_3_place_gp | 3.2 | overflow best 0.308 last 0.5783 rows 189 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3889384 | ot_s81sl_leaf__t53 | 5_1_grt | 2.1 | last meaningful line 1.0 h ago (279/1288 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1129837 | sle_fe_v2 | 3_3_place_gp | 1.5 | overflow best 0.1947 last 0.1947 rows 37 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-1078387 | sle_hc1 | 3_3_place_gp | 1.5 | overflow best 0.6542 last 0.6542 rows 29 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-1079228 | sle_hc1 | 3_3_place_gp | 1.5 | last meaningful line -0.0 h ago (404/404 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-1402432 | sle_stm_v1 | 3_3_place_gp | 1.4 | overflow best 0.0989 last 0.0989 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | pregrt_ff_hold | 13.7 | repair_TNS best 964348 last 964348 rows 752 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 15.0 | drt_violations best 60353 last 60353 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-1622361 | slw_sc_v2 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.1776 last 0.1776 rows 46 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2032935 | slw_su_c | 3_3_place_gp | 1.1 | overflow best 0.5761 last 0.5761 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 4.7 | last meaningful line 1.2 h ago (309/310 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1270035 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 1.4 | overflow best 0.742 last 0.7465 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1991564 | svc_hi_dsdv_svc_rs__t5_att | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2042481 | svc_lo_dsdv_svc_rs__t2 | port_bind | 1.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-3173203 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-125207-5007 | 125207 | signoff | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934713-23314 | 1934713 | drt | 3.0 | last meaningful line 2.5 h ago (239/239 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-1935857-24329 | 1935857 | drt | 3.0 | last meaningful line 0.6 h ago (235/235 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 5.1 | last meaningful line 1.5 h ago (1292/1293 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 5.1 | last meaningful line 0.0 h ago (5237/5237 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | macros_only_0 | 5.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | macros_only_0 | 5.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3377953-24131 | 3377953 | drt | 2.3 | last meaningful line 1.8 h ago (243/243 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-3390994-7347 | 3390994 | drt | 0.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3718674-18660 | 3718674 | drt | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3906078-8257 | 3906078 | drt | 0.2 | last meaningful line 0.2 h ago (216/216 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 4.3 | last meaningful line 0.0 h ago (1209/1209 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-3991436-3590 | 3991436 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3991803-17019 | 3991803 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-649452-24054 | 649452 | 3_3_place_gp | 1.7 | last meaningful line 0.2 h ago (52/52 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_3275173_pg_1076 | so_3275173_pg_1076 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3561815_ff_10890 | so_3561815_ff_10890 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_3561815_tt_10890 | so_3561815_tt_10890 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_3763472_ff_80177 | so_3763472_ff_80177 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | so_3763472_tt_80177 | so_3763472_tt_80177 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc9 | codex3-drt-ubuntu-1009775 | codex3-drt-ubuntu | 5_1_grt | 2.9 | last meaningful line 1.0 h ago (281/1288 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 5_1_grt | 26.1 | last meaningful line 0.1 h ago (179/179 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-3912241 | dsdv_slice_lepw_mu_LP__t2 | 3_3_place_gp | 1.6 | overflow best 0.7024 last 0.7024 rows 19 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_2_route | 5.6 | last meaningful line 0.5 h ago (263/264 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-3909768 | kv3_hg | 3_3_place_gp | 1.6 | overflow best 0.4718 last 0.4735 rows 9 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3628139 | kv3_hgi_v2 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3763451 | kv3_hgi_v5 | 3_3_place_gp | 1.7 | overflow best 0.222 last 0.2388 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3638618 | kv3_pc | 3_1_place_gp_skip_io | 1.7 | overflow best 0.2502 last 0.2502 rows 40 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3636210 | kv3_pc | 3_1_place_gp_skip_io | 1.7 | overflow best 0.3127 last 0.3127 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3192821 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.0 | overflow best 0.7727 last 0.7727 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3142719 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.356 last 0.356 rows 37 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-3851309 | kv3_pv_v1e | 3_3_place_gp | 1.6 | overflow best 0.6518 last 0.6546 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 4.1 | overflow best 0.2966 last 0.6751 rows 353 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-4158312 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.4 | overflow best 0.3019 last 0.4283 rows 116 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-5930 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.4 | overflow best 0.3043 last 0.5048 rows 72 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-196933 | ot_s81sl_leaf__t47 | 3_3_place_gp | 1.3 | overflow best 0.3049 last 0.5792 rows 90 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-86470 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.4 | overflow best 0.3164 last 0.6129 rows 83 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t58-4171957 | ot_s81sl_leaf__t58 | 3_3_place_gp | 1.4 | overflow best 0.2983 last 0.5216 rows 112 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t60-1459784 | ot_s81sl_leaf__t60 | 3_2_place_iop | 0.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t66-25216 | ot_s81sl_leaf__t66 | 3_3_place_gp | 1.4 | overflow best 0.3108 last 0.3377 rows 85 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t70-157900 | ot_s81sl_leaf__t70 | 3_3_place_gp | 1.3 | overflow best 0.3102 last 0.3285 rows 82 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | 6_report | 3.7 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 4.7 | last meaningful line 1.5 h ago (322/323 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v2__cle312294d-2284352 | slw_fe_v2 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 10.3 | drt_violations best 53584 last 53584 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 4.8 | last meaningful line 1.3 h ago (313/314 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_TT | 15.7 | last meaningful line 0.1 h ago (1056/1056 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1339327 | svc_hi_dsdv_svc_rs__t6_rs | 3_3_place_gp | 0.5 | overflow best 0.7141 last 0.7141 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1881825 | svc_lo_dsdv_svc_rs_w__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line -0.0 h ago (587/587 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1030166-13397 | 1030166 | drt | 0.7 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1101836-8200 | 1101836 | place | 0.7 | last meaningful line 0.0 h ago (914/914 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1393898-12207 | 1393898 | drt | 0.4 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1616691-1279 | 1616691 | route | 0.3 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1773863-32671 | 1773863 | drt | 0.2 | last meaningful line 0.1 h ago (208/208 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1788595-19741 | 1788595 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1803989-28860 | 1803989 | drt | 0.1 | last meaningful line 0.1 h ago (350/350 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1857603-20499 | 1857603 | drt | 0.1 | last meaningful line 0.1 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1880491-13558 | 1880491 | drt | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 5.9 | last meaningful line 5.5 h ago (245/246 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 5.6 | last meaningful line 0.4 h ago (281/281 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | otc-3257279-18699 | 3257279 | 3_3_place_gp | 2.0 | overflow best 0.7291 last 0.7291 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | macros_only_3 | 5.0 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_3 | 5.0 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3885277-15609 | 3885277 | drt | 1.6 | last meaningful line 0.0 h ago (821/821 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3885746-5308 | 3885746 | drt | 1.6 | last meaningful line 0.1 h ago (569/569 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3886947-5014 | 3886947 | drt | 1.6 | last meaningful line 0.1 h ago (558/558 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (265/266 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_1610972_short_23a6c75eda | so_1610972_short_23a6c75eda | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 3.3 | last meaningful line 3.3 h ago (10/10 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 4.4 | drt_violations best 1.02781e+06 last 1.02781e+06 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_2_route | 6.6 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_2_route | 6.1 | drt_violations best 69159 last 69159 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 19.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 21.9 | last meaningful line 3.8 h ago (274/1284 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 15.0 | last meaningful line 0.7 h ago (280/281 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q3__302.4x172.8_-15214 | kvcore-qkd_ectlk_q3__302.4x172.8_ | 5_1_grt | 1.0 | repair_TNS best 0 last 0 rows 96 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 30.2 | drt_violations best 16597 last 16597 rows 4 | before-window best 119507, window best 16597 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 14.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 6.3 | last meaningful line 1.5 h ago (286/287 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 14.2 | last meaningful line 0.1 h ago (839/839 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 5_1_grt | 6.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 14.0 | drt_violations best 99039 last 99039 rows 1 | before-window best 99039, window best 99039 | PROGRESS: drt_violations: active iteration at 39282 < best completed total 99039 (in-itera |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 11.1 | drt_violations best 39686 last 39686 rows 1 | before-window best 39686, window best 39686 | PROGRESS: drt_violations: active iteration at 18441 < best completed total 39686 (in-itera |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 14.2 | last meaningful line 0.5 h ago (2357/2357 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 13.9 | drt_violations best 2 last 2 rows 41 | before-window best 10503, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 10.7 | grt_overflow best 0 last 315 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 20.2 | repair_TNS best 99.444 last 99.444 rows 7 | before-window best 166.175, window best 99.444 | PROGRESS: repair_TNS improved 40.2 % in window |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 17.7 | drt_violations best 128255 last 128255 rows 1 | before-window best 128255, window best 128255 | PROGRESS: drt_violations: active iteration at 115870 < best completed total 128255 (in-ite |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 4_1_cts | 0.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 22.5 | grt_hold_TNS best 1.20013e+06 last 1.20013e+06 rows 20 | before-window best 1.40383e+06, window best 1.20013e+06 | PROGRESS: grt_hold_TNS improved 14.5 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 21.7 | drt_violations best 4209 last 4209 rows 13 | before-window best 11182, window best 4209 | PROGRESS: drt_violations improved 62.4 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 20.9 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best 151001 | PROGRESS: drt_violations: active iteration at 45416 < best completed total 151001 (in-iter |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 20.4 | last meaningful line 0.2 h ago (3091/3091 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 2.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 20.7 | last meaningful line 0.2 h ago (633/633 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 7.0 | drt_violations best 195033 last 195033 rows 1 | before-window best 195033, window best 195033 | PROGRESS: drt_violations: active iteration at 113642 < best completed total 195033 (in-ite |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | tt_setup_repair | 6.5 | repair_TNS best 0 last 0 rows 1303 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

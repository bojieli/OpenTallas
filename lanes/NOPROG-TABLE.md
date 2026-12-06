# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 289, 'NO-DATA': 13, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 16.6 | drt_violations best 180193 last 180193 rows 1 | before-window best 180193, window best 180193 | NO-PROGRESS: drt_violations best 180193 vs 180193 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 12.8 | last meaningful line 11.3 h ago (56/447 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 8.6 | last meaningful line 7.0 h ago (56/404 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 4.4 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:128719 -> 10:110746 | GRT-LABEL: DESIGN-FAIL: overflow 110746 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t4_2 | codex2-headdie-route-t4_2 | drt | 2.5 | last meaningful line 0.1 h ago (1130/1130 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_13 | codex2-headdie-route-t5_13 | drt | 0.2 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_17 | codex2-headdie-route-t5_17 | drt | 0.2 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_20 | codex2-headdie-route-t5_20 | drt | 0.2 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_24 | codex2-headdie-route-t5_24 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_22 | codex2-headdie-route-t6_22 | drt | 0.4 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_24 | codex2-headdie-route-t6_24 | shorts | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_6 | codex2-headdie-route-t6_6 | drt | 0.2 | last meaningful line 0.0 h ago (442/442 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_8 | codex2-headdie-route-t6_8 | drt | 0.2 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_1 | codex2-headdie-route-t7_1 | drt | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_11 | codex2-headdie-route-t7_11 | drt | 0.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t7_15 | codex2-headdie-route-t7_15 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex3-drt-ubuntu-784536 | codex3-drt-ubuntu | 5_1_grt | 0.1 | last meaningful line -0.0 h ago (94/94 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex3-drt-ubuntu-785365 | codex3-drt-ubuntu | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2947415 | cbf_q00 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-2618218 | cbn_q01 | 3_3_place_gp | 1.4 | overflow best 0.2386 last 0.2386 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 13.3 | last meaningful line 0.3 h ago (278/278 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v6-3339294 | kv3_hgi_v6 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (508/508 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3691607 | kv3_pc | 2_1_floorplan | 0.8 | repair_Viol best 7562 last 7562 rows 476 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line 0.2 h ago (1345/1345 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 2_1_floorplan | 1.4 | last meaningful line 0.1 h ago (1347/1347 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line 0.0 h ago (1348/1348 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 2_1_floorplan | 1.3 | last meaningful line 0.1 h ago (1352/1352 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2380182 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.5 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 2_1_floorplan | 1.2 | last meaningful line 0.0 h ago (1342/1342 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2703103 | kv3_pc_v1 | 3_2_place_iop | 1.4 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12-2428685 | kv3_pv_v12 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.8067 last 0.8067 rows 10 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2450694 | kv3_pv_v4n | 3_1_place_gp_skip_io | 1.5 | overflow best 0.8377 last 0.8583 rows 15 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7-2320815 | kv3_pv_v7 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8482 last 0.855 rows 8 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_1_grt | 5.6 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | postcts_gate_TT | 5.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-1717485 | ot_s81sl_leaf__t15 | 3_3_place_gp | 2.0 | overflow best 0.5485 last 0.5485 rows 30 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t21-689463 | ot_s81sl_leaf__t21 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2340087 | ot_s81sl_leaf__t22 | 3_3_place_gp | 1.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3716611 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8264 last 0.8264 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1525558 | ot_s81sl_leaf__t34 | 3_3_place_gp | 2.2 | overflow best 0.4532 last 0.4532 rows 22 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-3715919 | ot_s81sl_leaf__t37 | 3_3_place_gp | 0.8 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t4-1332958 | ot_s81sl_leaf__t4 | 3_3_place_gp | 2.3 | overflow best 0.599 last 0.599 rows 20 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3797889 | ot_s81sl_leaf__t40 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6527 last 0.6533 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-3523740 | ot_s81sl_leaf__t42 | 3_3_place_gp | 0.9 | overflow best 0.6339 last 0.6339 rows 18 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-1650213 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.0 | overflow best 0.5266 last 0.5266 rows 31 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl501e5681-4001693 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 3_3_place_gp | 2.0 | overflow best 0.5735 last 0.5842 rows 19 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-85861 | ot_s81sl_leaf__t6 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (1198/1198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 11.4 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 6.1 | overflow best 0.3075 last 0.3297 rows 203 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-1790019 | ot_s81sl_leaf__t73 | 3_3_place_gp | 1.9 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v2__cl9f076a5c-609146 | slw_st_a_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 14.2 | last meaningful line 1.8 h ago (278/279 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 14.5 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | tt_setup_repair_grt | 18.6 | last meaningful line 0.1 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (328/328 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 14.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-683498 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 5.6 | last meaningful line 3.0 h ago (1217/1224 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | run | 5.3 | last meaningful line 5.3 h ago (1/1 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 5.3 | last meaningful line 5.3 h ago (1/1 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 1.4 | last meaningful line 0.5 h ago (158/158 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 11.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-316167-23070 | 316167 | route | 0.3 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3552093-8267 | 3552093 | drt | 0.9 | last meaningful line 0.2 h ago (200/200 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3603106-9926 | 3603106 | drt | 0.9 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3813319-17215 | 3813319 | drt | 0.8 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-403949-25674 | 403949 | generate_abstract | 0.3 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-594267-31131 | 594267 | drt | 0.2 | last meaningful line 0.2 h ago (188/188 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-625175-30365 | 625175 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-730757-15520 | 730757 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-730758-23928 | 730758 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 5.8 | last meaningful line 1.0 h ago (286/287 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | so_3857442_ff_91597 | so_3857442_ff_91597 | generate_abstract | 0.7 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | so_3857442_tt_91597 | so_3857442_tt_91597 | generate_abstract | 0.7 | last meaningful line 0.2 h ago (82/82 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | svc-arrival-r2-start-1206 | svc-arrival-r2-start | gc397n.launch | 0.8 | last meaningful line 0.0 h ago (1236/1236 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 3.9 | last meaningful line 3.8 h ago (10/10 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 5.0 | last meaningful line 4.8 h ago (10/10 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t9_3 | codex2-headdie-route-t9_3 | drt | 1.5 | last meaningful line 0.0 h ago (1147/1147 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 5_1_grt | 5.6 | last meaningful line 0.8 h ago (168/168 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 10.3 | last meaningful line 1.0 h ago (283/284 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2553290 | cbf_q01_s2 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-9043 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-702842 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1803137 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_LP__t2-551553 | dsdv_slice_lepe_mu_LP__t2 | 3_3_place_gp | 2.0 | overflow best 0.3558 last 0.3558 rows 23 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_FF | 11.0 | last meaningful line 0.3 h ago (3060/3060 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | pregrt_ff_hold | 13.8 | repair_TNS best 12115.9 last 12115.9 rows 625 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2560574 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_measure_grt | 9.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | merged_gds_drc | 6.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | merged_gds_drc | 6.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | merged_gds_drc | 6.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | merged_gds_drc | 6.3 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3121916 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 1.2 | overflow best 0.7263 last 0.7329 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 3.1 | overflow best 0.2982 last 0.3911 rows 179 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-1557600 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t10-3193564 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.2 | last meaningful line 0.3 h ago (137/137 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_3_place_gp | 2.8 | overflow best 0.3013 last 0.482 rows 126 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-3166804 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.2 | last meaningful line 0.3 h ago (350/350 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-3792482 | ot_s81sl_leaf__t16 | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 3.0 | overflow best 0.3153 last 0.4931 rows 113 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-53127 | ot_s81sl_leaf__t24 | 3_3_place_gp | 0.9 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t26-3234769 | ot_s81sl_leaf__t26 | 3_3_place_gp | 1.2 | overflow best 0.6495 last 0.6495 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-3475644 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (456/456 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t39-1379118 | ot_s81sl_leaf__t39 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6159 last 0.6159 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 3_3_place_gp | 3.0 | overflow best 0.2123 last 0.2123 rows 205 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t41-3116002 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.2 | last meaningful line 0.3 h ago (236/236 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 2.9 | overflow best 0.308 last 0.5455 rows 110 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3118675 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.2 | overflow best 0.5638 last 0.5647 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t59-2291998 | ot_s81sl_leaf__t59 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9898 last 0.9898 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-770239 | ot_s81sl_leaf__t61 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6671 last 0.6671 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t69-3377685 | ot_s81sl_leaf__t69 | 3_3_place_gp | 1.1 | overflow best 0.5768 last 0.5768 rows 27 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 10.4 | repair_Remaining best 402021 last 402021 rows 42 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 11.1 | last meaningful line 0.2 h ago (1997/2032 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 9.6 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_2_route | 11.1 | last meaningful line 0.1 h ago (137/137 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 10.6 | last meaningful line 2.0 h ago (286/287 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 10.6 | repair_Remaining best 372883 last 372883 rows 83 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 10.6 | last meaningful line 1.5 h ago (157/157 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 9.2 | last meaningful line 2.0 h ago (158/158 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 1.0 | repair_Viol best 4030 last 4030 rows 469 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-4005581 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.9 | repair_Viol best 4035 last 4035 rows 1269 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3421688 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7534 last 0.7534 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1318045 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.5 | repair_Viol best 4037 last 4037 rows 50 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-344838 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.8 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-516625 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (698/698 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1712808 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 10.2 | last meaningful line 0.8 h ago (158/158 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 5_1_grt | 5.9 | repair_TNS best 140792 last 140792 rows 10 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvcore-qkd_ectlk_q3__216x172.8_-2825622 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_4_place_resized | 2.8 | repair_Remaining best 11621 last 11621 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 3.4 | last meaningful line 3.3 h ago (90/90 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1385214-15379 | 1385214 | drt | 1.8 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 5.4 | last meaningful line 5.3 h ago (90/90 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-1466629-29291 | 1466629 | drt | 0.5 | last meaningful line 0.1 h ago (240/240 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1711776-24857 | 1711776 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-1763556-32733 | 1763556 | drt | 0.4 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1817394-14496 | 1817394 | drt | 1.6 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-185357-28498 | 185357 | drt | 0.9 | last meaningful line 0.0 h ago (656/656 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2022509-12326 | 2022509 | drt | 1.5 | last meaningful line 0.0 h ago (468/468 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2058576-24861 | 2058576 | drt | 0.3 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2087381-23066 | 2087381 | drt | 0.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 3.0 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2488267-6167 | 2488267 | drt | 0.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2505660-5916 | 2505660 | drt | 0.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2517798-8824 | 2517798 | drt | 1.4 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2517799-18572 | 2517799 | drt | 1.4 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2523073-16655 | 2523073 | drt | 1.4 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2524793-8321 | 2524793 | drt | 1.4 | last meaningful line 0.0 h ago (817/817 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2525459-6742 | 2525459 | drt | 1.4 | last meaningful line 0.0 h ago (489/489 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2542448-19369 | 2542448 | drt | 0.2 | last meaningful line 0.1 h ago (211/211 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 2.8 | last meaningful line 0.2 h ago (567/567 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 2.8 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2719565-30012 | 2719565 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2787374-8115 | 2787374 | drt | 1.3 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2862455-18974 | 2862455 | drt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-291412-5959 | 291412 | gen_lint_yosys | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2952395-3302 | 2952395 | drt | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2953045-5811 | 2953045 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (203/204 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 2.6 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 2.6 | last meaningful line 0.1 h ago (631/631 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-3712789-4627 | 3712789 | drt | 1.1 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3825022-18258 | 3825022 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 2.1 | last meaningful line 0.1 h ago (300/300 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3941431-14975 | 3941431 | resume.otrun | 2.4 | last meaningful line 2.3 h ago (15/15 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-3967065-13575 | 3967065 | drt | 1.0 | last meaningful line 0.1 h ago (281/281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 3.9 | last meaningful line 0.0 h ago (1122/1122 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 3.8 | last meaningful line 0.0 h ago (1097/1097 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 3.8 | last meaningful line 0.0 h ago (736/736 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-831898-23789 | 831898 | drt | 1.9 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-838246-14590 | 838246 | drt | 1.9 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-849948-25002 | 849948 | drt | 1.9 | last meaningful line 0.0 h ago (699/699 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-854116-20664 | 854116 | drt | 1.9 | last meaningful line 0.1 h ago (552/552 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-854384-22731 | 854384 | drt | 1.9 | last meaningful line 0.1 h ago (517/517 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 1.9 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-884102-7153 | 884102 | drt | 1.9 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 1.9 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 0.9 | last meaningful line 0.2 h ago (278/278 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | tt_setup_measure | 3.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | generate_abstract | 16.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | abstract_exact | 14.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | abstract_exact | 14.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (1250/1281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-1776410 | coll_ft | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1734/1735 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-coll_s-1496904 | coll_s | 3_3_place_gp | 0.6 | overflow best 0.721 last 0.721 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-782055 | hd_lep0N | 3_3_place_gp | 0.9 | overflow best 0.5369 last 0.5369 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-906106 | hd_lep0N_w | 3_3_place_gp | 0.8 | overflow best 0.2023 last 0.2023 rows 35 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1565148 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (538/538 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-1615608 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (538/538 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1338376 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 3_3_place_gp | 2.7 | overflow best 0.3366 last 0.7733 rows 44 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-348625 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-171288 | kv3_pc_v1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1851308 | kv3_pv | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-4101217 | ot_s81sl_leaf__t10 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (275/276 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.1 | overflow best 0.3048 last 0.5415 rows 121 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 3.6 | overflow best 0.3008 last 0.3536 rows 125 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1427231 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.5 | overflow best 0.2978 last 0.561 rows 151 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 3.6 | overflow best 0.3016 last 0.3504 rows 270 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_3_place_gp | 2.4 | overflow best 0.3142 last 0.4418 rows 121 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3889384 | ot_s81sl_leaf__t53 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (279/1283 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-phy__t1-2788085 | phy__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1129837 | sle_fe_v2 | 3_3_place_gp | 0.7 | overflow best 0.3999 last 0.3999 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-1078387 | sle_hc1 | 3_1_place_gp_skip_io | 0.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-1079228 | sle_hc1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9987 last 0.9987 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1874403 | sle_st_a_v2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-1402432 | sle_stm_v1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8972 last 0.8972 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | pregrt_ff_hold | 12.9 | repair_TNS best 1.53238e+06 last 1.53238e+06 rows 340 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 14.3 | last meaningful line 0.4 h ago (295/296 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-1622361 | slw_sc_v2 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.987 last 0.987 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2032935 | slw_su_c | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3130125 | slw_su_c | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 4.0 | last meaningful line 1.5 h ago (307/308 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1270035 | svc_hi_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9472 last 0.9639 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1991564 | svc_hi_dsdv_svc_rs__t5_att | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (368/368 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2042481 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.4 | last meaningful line -0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1810141-5494 | 1810141 | drt | 0.5 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934713-23314 | 1934713 | drt | 2.2 | last meaningful line 1.8 h ago (239/239 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-1935857-24329 | 1935857 | drt | 2.2 | last meaningful line 1.8 h ago (233/233 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 4.3 | last meaningful line 1.5 h ago (1290/1291 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-2666355-10216 | 2666355 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2688345-1938 | 2688345 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | publish | 4.3 | last meaningful line 0.0 h ago (1137/1137 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-2759316-8042 | 2759316 | drt | 0.1 | last meaningful line 0.1 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2794265-9868 | 2794265 | fresh_drt | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_2 | 4.3 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_2 | 4.2 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3377953-24131 | 3377953 | drt | 1.6 | last meaningful line 1.0 h ago (243/243 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3377955-5469 | 3377955 | drt | 1.6 | last meaningful line 1.0 h ago (240/240 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 3.6 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-649452-24054 | 649452 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_164203_short_ff5851ebc2 | so_164203_short_ff5851ebc2 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2483526_ff_97089 | so_2483526_ff_97089 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | so_2483526_tt_97089 | so_2483526_tt_97089 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | codex3-drt-ubuntu-1009775 | codex3-drt-ubuntu | 5_1_grt | 2.4 | last meaningful line 0.5 h ago (281/1286 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 5_1_grt | 25.6 | last meaningful line 0.2 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-3912241 | dsdv_slice_lepw_mu_LP__t2 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2214 last 0.2214 rows 40 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_2_route | 5.1 | last meaningful line 0.3 h ago (261/262 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-3909768 | kv3_hg | 3_1_place_gp_skip_io | 1.1 | overflow best 0.6123 last 0.6123 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 4.5 | last meaningful line 3.5 h ago (317/1327 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3628139 | kv3_hgi_v2 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (341/341 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3763451 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7015 last 0.7736 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3638618 | kv3_pc | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7877 last 0.8597 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3636210 | kv3_pc | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7856 last 0.7864 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3192821 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9043 last 0.9109 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3142719 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.8336 last 0.8933 rows 15 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-3851309 | kv3_pv_v1e | 3_1_place_gp_skip_io | 1.1 | overflow best 0.2649 last 0.2649 rows 31 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.6 | overflow best 0.2966 last 0.6594 rows 319 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-4158312 | ot_s81sl_leaf__t33 | 3_3_place_gp | 0.9 | overflow best 0.3192 last 0.3735 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-4008132 | ot_s81sl_leaf__t38 | 3_3_place_gp | 1.0 | overflow best 0.5896 last 0.5896 rows 3 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-5930 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (186/186 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-196933 | ot_s81sl_leaf__t47 | 3_3_place_gp | 0.8 | overflow best 0.4377 last 0.4377 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-86470 | ot_s81sl_leaf__t56 | 3_3_place_gp | 0.9 | overflow best 0.5971 last 0.5993 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t58-4171957 | ot_s81sl_leaf__t58 | 3_3_place_gp | 0.9 | overflow best 0.4279 last 0.4576 rows 31 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t66-25216 | ot_s81sl_leaf__t66 | 3_3_place_gp | 0.9 | overflow best 0.5402 last 0.5402 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t70-157900 | ot_s81sl_leaf__t70 | 3_3_place_gp | 0.8 | overflow best 0.5988 last 0.605 rows 4 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | postcts_gate_FF | 3.2 | last meaningful line 0.0 h ago (51985/51985 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 4.2 | last meaningful line 1.0 h ago (322/323 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v2__cle312294d-2284352 | slw_fe_v2 | 3_4_place_resized | 2.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 9.8 | drt_violations best 53584 last 53584 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 4.3 | last meaningful line 1.5 h ago (311/312 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_TT | 15.2 | last meaningful line 0.3 h ago (1054/1054 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1010586-29396 | 1010586 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1030166-13397 | 1030166 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1101836-8200 | 1101836 | place | 0.2 | last meaningful line 0.0 h ago (538/538 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1172667-23296 | 1172667 | drt | 0.1 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1175386-31956 | 1175386 | drt | 0.1 | last meaningful line 0.1 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1177735-14212 | 1177735 | drt | 0.1 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1182315-16578 | 1182315 | drt | 0.1 | last meaningful line 0.1 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1256212-17092 | 1256212 | merge | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1288191-4384 | 1288191 | repair.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 5.9 | drt_violations best 291007 last 291007 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 5.4 | last meaningful line 5.0 h ago (245/246 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 5.1 | last meaningful line 0.4 h ago (279/279 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-3006893-11005 | 3006893 | shorts.otrun | 1.7 | last meaningful line 1.5 h ago (13/13 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-3257279-18699 | 3257279 | place.otrun | 1.5 | last meaningful line 0.1 h ago (741/741 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3578572-19325 | 3578572 | generate_abstract | 4.6 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | macros_only_3 | 4.5 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_3 | 4.5 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3884774-23871 | 3884774 | drt | 1.1 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3885277-15609 | 3885277 | drt | 1.1 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3885746-5308 | 3885746 | drt | 1.1 | last meaningful line 0.1 h ago (559/559 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3886947-5014 | 3886947 | drt | 1.1 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3890231-3930 | 3890231 | drt | 1.1 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3891945-22054 | 3891945 | drt | 1.1 | last meaningful line 0.0 h ago (813/813 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3892794-2941 | 3892794 | shorts | 1.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-422814-26407 | 422814 | drt | 0.6 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 4.1 | drt_violations best 3297 last 3297 rows 4 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_2_route | 2.3 | last meaningful line 0.3 h ago (262/262 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 2.8 | last meaningful line 2.8 h ago (10/10 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 3.9 | last meaningful line 0.4 h ago (326/327 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | postcts_gate_FF | 6.1 | last meaningful line 0.0 h ago (731/731 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_2_route | 5.6 | drt_violations best 69159 last 69159 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 6.0 | last meaningful line 0.1 h ago (9708/9708 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 19.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 3.9 | last meaningful line 0.0 h ago (1559/1559 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 21.4 | last meaningful line 3.3 h ago (274/1284 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q3__302.4x172.8_-15214 | kvcore-qkd_ectlk_q3__302.4x172.8_ | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 34 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 29.7 | drt_violations best 16597 last 16597 rows 4 | before-window best 119507, window best 16597 | PROGRESS: drt_violations improved 86.1 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 13.7 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 124358 < best completed total 197382 (in-ite |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 13.5 | drt_violations best 99039 last 99039 rows 1 | before-window best 99039, window best 99039 | PROGRESS: drt_violations: active iteration at 47076 < best completed total 99039 (in-itera |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 10.6 | drt_violations best 39686 last 39686 rows 1 | before-window best 39686, window best 39686 | PROGRESS: drt_violations: active iteration at 22688 < best completed total 39686 (in-itera |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 13.7 | last meaningful line 0.0 h ago (2357/2357 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 13.4 | drt_violations best 2 last 2 rows 37 | before-window best 73112, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 19.7 | last meaningful line 0.5 h ago (2990/2990 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 17.0 | drt_violations best 128255 last 128255 rows 1 | before-window best 128255, window best 128255 | PROGRESS: drt_violations: active iteration at 122687 < best completed total 128255 (in-ite |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 21.7 | grt_hold_TNS best 1.21346e+06 last 1.21346e+06 rows 18 | before-window best 1.4166e+06, window best 1.21346e+06 | PROGRESS: grt_hold_TNS improved 14.3 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 21.2 | drt_violations best 4209 last 4209 rows 13 | before-window best 11182, window best 4209 | PROGRESS: drt_violations improved 62.4 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 20.4 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best 151001 | PROGRESS: drt_violations: active iteration at 49596 < best completed total 151001 (in-iter |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 19.9 | repair_TNS best 314.556 last 314.556 rows 9 | before-window best 463.601, window best 314.556 | PROGRESS: repair_TNS improved 32.1 % in window |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 2.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 20.2 | last meaningful line 0.2 h ago (631/631 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 6.5 | drt_violations best 195033 last 195033 rows 1 | before-window best 195033, window best 195033 | PROGRESS: drt_violations: active iteration at 132444 < best completed total 195033 (in-ite |  |

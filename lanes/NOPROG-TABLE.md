# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 317, 'NO-DATA': 13, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 16.7 | drt_violations best 128255 last 128255 rows 1 | before-window best 128255, window best 128255 | NO-PROGRESS: drt_violations best 128255 vs 128255 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 16.3 | drt_violations best 180193 last 180193 rows 1 | before-window best 180193, window best 180193 | NO-PROGRESS: drt_violations best 180193 vs 180193 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 24.8 | repair_Violations best 154831 last 154944 rows 151 | before-window best 155655, window best 154831 | NO-PROGRESS: repair_Violations best 154831 vs 155655 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (CODEX-Q decides; never  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 12.1 | last meaningful line 10.5 h ago (56/446 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 7.9 | last meaningful line 6.3 h ago (56/403 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 12.9 | last meaningful line 6.2 h ago (38452/38452 lines) | NO-PROGRESS: no new non-iteration log line for 6.2 h | REPORTED (cancel next pass) |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 3.9 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:128719 -> 10:110746 | GRT-LABEL: DESIGN-FAIL: overflow 110746 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t4_2 | codex2-headdie-route-t4_2 | drt | 2.0 | last meaningful line 0.1 h ago (860/860 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_22 | codex2-headdie-route-t4_22 | drt | 0.2 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_26 | codex2-headdie-route-t4_26 | drt | 0.0 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_5 | codex2-headdie-route-t4_5 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_9 | codex2-headdie-route-t4_9 | drt | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_1 | codex2-headdie-route-t6_1 | drt | 0.4 | last meaningful line 0.0 h ago (715/715 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_11 | codex2-headdie-route-t6_11 | drt | 0.2 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_15 | codex2-headdie-route-t6_15 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_17 | codex2-headdie-route-t6_17 | drt | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_19 | codex2-headdie-route-t6_19 | drt | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_20 | codex2-headdie-route-t6_20 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t6_24 | codex2-headdie-route-t6_24 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2947415 | cbf_q00 | 3_3_place_gp | 0.8 | overflow best 0.4733 last 0.4733 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 20.9 | last meaningful line 2.8 h ago (274/1283 lines) | YOUNG: evidence 5.6 h < 6 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-2618218 | cbn_q01 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.2472 last 0.2472 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 12.8 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v6-3339294 | kv3_hgi_v6 | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1318/1318 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3691607 | kv3_pc | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 2_1_floorplan | 0.7 | repair_Viol best 8515 last 8515 rows 268 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 2_1_floorplan | 0.9 | repair_Viol best 8514 last 8514 rows 195 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 2_1_floorplan | 0.7 | repair_Viol best 8508 last 8508 rows 100 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 2_1_floorplan | 0.7 | repair_Viol best 8509 last 8509 rows 376 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 2_1_floorplan | 0.8 | repair_Viol best 8513 last 8513 rows 367 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2380182 | kv3_pc_v1 | 2_1_floorplan | 1.0 | last meaningful line -0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 2_1_floorplan | 0.7 | repair_Viol best 8515 last 8515 rows 132 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2703103 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v12-2428685 | kv3_pv_v12 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2450694 | kv3_pv_v4n | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (84/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7-2320815 | kv3_pv_v7 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_1_grt | 5.1 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_1_grt | 5.1 | last meaningful line -0.0 h ago (517/517 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-1717485 | ot_s81sl_leaf__t15 | 3_3_place_gp | 1.5 | overflow best 0.6374 last 0.6374 rows 4 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2340087 | ot_s81sl_leaf__t22 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.7839 last 0.7839 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3716611 | ot_s81sl_leaf__t24 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1041/1041 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1525558 | ot_s81sl_leaf__t34 | 3_3_place_gp | 1.7 | overflow best 0.6335 last 0.6335 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-3715919 | ot_s81sl_leaf__t37 | 2_4_floorplan_pdn | 0.3 | last meaningful line -0.0 h ago (1074/1074 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t4-1332958 | ot_s81sl_leaf__t4 | 3_3_place_gp | 1.8 | last meaningful line 0.3 h ago (254/254 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3797889 | ot_s81sl_leaf__t40 | 2_3_floorplan_tapcell | 0.2 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-3523740 | ot_s81sl_leaf__t42 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-1650213 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.5 | overflow best 0.6303 last 0.6303 rows 2 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl501e5681-4001693 | ot_s81sl_leaf__t54 | 2_1_floorplan | 0.2 | last meaningful line -0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 3_3_place_gp | 1.5 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 10.9 | last meaningful line 0.2 h ago (281/281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 5.6 | overflow best 0.3075 last 0.6502 rows 181 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-1790019 | ot_s81sl_leaf__t73 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.4145 last 0.4145 rows 32 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 13.7 | last meaningful line 1.5 h ago (276/277 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 14.0 | last meaningful line 1.3 h ago (276/277 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 13.9 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-3806223 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | 1_synth | 0.3 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (1217/1223 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | macros_only_1 | 4.8 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | macros_only_1 | 4.8 | last meaningful line 0.2 h ago (194/194 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-19292-1235 | 19292 | gen_lint_check | 0.0 | last meaningful line -0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2658882-30643 | 2658882 | drt | 0.9 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-31529-6896 | 31529 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3552093-8267 | 3552093 | drt | 0.4 | last meaningful line 0.2 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3603106-9926 | 3603106 | drt | 0.4 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3813319-17215 | 3813319 | drt | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3856591-10635 | 3856591 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3856753-9897 | 3856753 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3857138-4115 | 3857138 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 5.3 | last meaningful line 1.5 h ago (284/285 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | so_3083851_ff_56382 | so_3083851_ff_56382 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3083851_tt_56382 | so_3083851_tt_56382 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3857442_ff_91597 | so_3857442_ff_91597 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3857442_tt_91597 | so_3857442_tt_91597 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | svc-arrival-r2-start-1206 | svc-arrival-r2-start | g207.36.otrun | 0.3 | last meaningful line -0.0 h ago (1238/1238 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 3.4 | last meaningful line 3.3 h ago (10/10 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 4.5 | last meaningful line 4.3 h ago (10/10 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t9_3 | codex2-headdie-route-t9_3 | drt | 1.0 | last meaningful line 0.0 h ago (818/818 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 5_1_grt | 5.1 | last meaningful line 0.5 h ago (167/167 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 9.8 | last meaningful line 1.5 h ago (281/282 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2553290 | cbf_q01_s2 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (153/153 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 10.1 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-9043 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t5-702842 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_LP__t2-551553 | dsdv_slice_lepe_mu_LP__t2 | 3_3_place_gp | 1.5 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_FF | 10.5 | last meaningful line 0.0 h ago (3054/3054 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | pregrt_ff_hold | 13.3 | repair_TNS best 98195.9 last 98195.9 rows 147 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 13.2 | repair_TNS best 641.92 last 641.92 rows 653 | YOUNG: current repair table younger than 2 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2560574 | kv3_pc_v1 | 2_1_floorplan | 0.9 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_repair_grt | 8.9 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | merged_gds_drc | 5.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | merged_gds_drc | 5.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 6_report | 5.8 | last meaningful line -0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | merged_gds_drc | 5.8 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 4.2 | last meaningful line 0.8 h ago (291/703 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3121916 | ot_s81sl_kv_leaf__t3 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7389 last 0.7389 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 2.6 | overflow best 0.2986 last 0.3775 rows 131 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-1557600 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t10-3193564 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2678 last 0.2678 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_3_place_gp | 2.3 | overflow best 0.3013 last 0.4251 rows 73 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-3166804 | ot_s81sl_leaf__t13 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.3367 last 0.3367 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-3792482 | ot_s81sl_leaf__t16 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8397 last 0.8678 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 2.5 | overflow best 0.3248 last 0.3885 rows 79 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-53127 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8216 last 0.8345 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1934946 | ot_s81sl_leaf__t25 | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t26-3234769 | ot_s81sl_leaf__t26 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t32-3475644 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8618 last 0.8618 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t35-2422157 | ot_s81sl_leaf__t35 | 3_3_place_gp | 2.4 | overflow best 0.2989 last 0.459 rows 129 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t39-1379118 | ot_s81sl_leaf__t39 | selrange | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 3_3_place_gp | 2.5 | overflow best 0.2982 last 0.3751 rows 152 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t41-3116002 | ot_s81sl_leaf__t41 | 3_2_place_iop | 0.7 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 2.4 | overflow best 0.308 last 0.5014 rows 72 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-3118675 | ot_s81sl_leaf__t53 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2846 last 0.2846 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-770239 | ot_s81sl_leaf__t61 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t69-3377685 | ot_s81sl_leaf__t69 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | postplace_setup | 6.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 10.6 | last meaningful line 0.3 h ago (1997/2003 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 9.1 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_2_route | 10.6 | last meaningful line -0.0 h ago (84/84 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 10.1 | last meaningful line 1.5 h ago (286/287 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 10.1 | last meaningful line 0.1 h ago (307/350 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 10.1 | last meaningful line 1.0 h ago (157/157 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 8.7 | last meaningful line 2.5 h ago (157/157 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 1_2_yosys | 0.5 | last meaningful line 0.1 h ago (425/425 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1-4005581 | svc_hi_dsdv_svc_rs__t1 | port_bind | 0.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3421688 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9877 last 0.9877 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1318045 | svc_hi_dsdv_svc_rs__t4_att | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (320/320 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-344838 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.3 | last meaningful line -0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-516625 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 9.7 | last meaningful line 0.3 h ago (158/158 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (124/124 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | kvcore-qkd_ectlk_q3__216x172.8_-2825622 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 2.3 | overflow best 0.2963 last 0.3137 rows 259 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 2.9 | last meaningful line 2.8 h ago (90/90 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1385214-15379 | 1385214 | drt | 1.3 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 4.9 | last meaningful line 4.8 h ago (90/90 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-1533500-31383 | 1533500 | drt | 1.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1711776-24857 | 1711776 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1817394-14496 | 1817394 | drt | 1.1 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-185357-28498 | 185357 | drt | 0.4 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1862025-5598 | 1862025 | drt | 1.1 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1899829-6734 | 1899829 | drt | 1.1 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2022509-12326 | 2022509 | drt | 1.0 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2057378-2366 | 2057378 | drt | 1.0 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 2.5 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-2218698-17883 | 2218698 | drt | 1.0 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2509895-29760 | 2509895 | drt | 0.9 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2515555-24065 | 2515555 | drt | 0.9 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2517798-8824 | 2517798 | drt | 0.9 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2517799-18572 | 2517799 | drt | 0.9 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2521182-18833 | 2521182 | drt | 0.9 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2522186-14954 | 2522186 | drt | 0.9 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2523073-16655 | 2523073 | drt | 0.9 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2523791-19638 | 2523791 | drt | 0.9 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2524281-30452 | 2524281 | drt | 0.9 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2524610-18665 | 2524610 | drt | 0.9 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2524793-8321 | 2524793 | drt | 0.9 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2525459-6742 | 2525459 | drt | 0.9 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2535344-26557 | 2535344 | drt | 0.9 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2547941-3326 | 2547941 | drt | 0.9 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2603161-27394 | 2603161 | drt | 0.9 | last meaningful line 0.0 h ago (300/300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 2.3 | last meaningful line 0.2 h ago (563/563 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 2.3 | last meaningful line 0.1 h ago (647/647 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2787374-8115 | 2787374 | drt | 0.8 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2789143-6134 | 2789143 | drt | 0.8 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-291412-5959 | 291412 | gen_lint_yosys | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (203/204 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 2.1 | last meaningful line 0.1 h ago (523/523 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3378900-29161 | 3378900 | drt | 2.1 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 2.1 | last meaningful line 0.1 h ago (619/619 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3712789-4627 | 3712789 | drt | 0.6 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3825022-18258 | 3825022 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 1.6 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3941431-14975 | 3941431 | resume.otrun | 1.9 | last meaningful line 1.8 h ago (15/15 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3967065-13575 | 3967065 | drt | 0.5 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 3.4 | last meaningful line 0.0 h ago (857/857 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 3.3 | last meaningful line 0.0 h ago (944/944 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 3.3 | last meaningful line 0.2 h ago (644/644 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-827318-15582 | 827318 | drt | 1.4 | last meaningful line 0.1 h ago (294/294 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-831898-23789 | 831898 | drt | 1.4 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-838246-14590 | 838246 | drt | 1.4 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-849868-3544 | 849868 | drt | 1.4 | last meaningful line -0.0 h ago (905/905 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-849948-25002 | 849948 | drt | 1.4 | last meaningful line 0.1 h ago (513/513 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-852256-19032 | 852256 | drt | 1.4 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-854116-20664 | 854116 | drt | 1.4 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-854370-31017 | 854370 | drt | 1.4 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-854384-22731 | 854384 | drt | 1.4 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-856321-18725 | 856321 | drt | 1.4 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-856643-2347 | 856643 | drt | 1.4 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 1.4 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-857548-19920 | 857548 | drt | 1.4 | last meaningful line 0.1 h ago (289/289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-857676-9075 | 857676 | drt | 1.4 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-884102-7153 | 884102 | drt | 1.4 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 1.4 | last meaningful line 0.1 h ago (309/309 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1360140 | codex3-drt-ubuntu | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (273/1282 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1361277 | codex3-drt-ubuntu | 5_1_grt | 2.3 | last meaningful line 0.7 h ago (270/1280 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2609936 | cbf_q00_s2 | postplace_setup | 1.7 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | tt_setup_repair | 3.1 | repair_TNS best 35758.7 last 35758.7 rows 237 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | generate_abstract | 16.3 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | generate_abstract | 14.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | generate_abstract | 14.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (1215/1218 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_ft__cla4a25d77-1776410 | coll_ft | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (1552/1552 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-coll_s-1496904 | coll_s | 2_1_floorplan | 0.4 | repair_Viol best 1646 last 1646 rows 1310 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-782055 | hd_lep0N | 3_3_place_gp | 0.6 | overflow best 0.8425 last 0.8425 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-906106 | hd_lep0N_w | 3_3_place_gp | 0.6 | overflow best 0.6065 last 0.6065 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-1565148 | kv3_hg_v1__r889141819 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-1615608 | kv3_hg_v1__r88f4bfb40 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (595/595 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v2__cle0015330-1338376 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (493/493 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (528/528 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-348625 | kv3_pc_v1 | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1343/1343 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-171288 | kv3_pc_v1 | 2_3_floorplan_tapcell | 0.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1851308 | kv3_pv | 3_4_place_resized | 2.0 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-4101217 | ot_s81sl_leaf__t10 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 2.8 | overflow best 0.3048 last 0.6147 rows 101 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 3.3 | overflow best 0.3008 last 0.5154 rows 111 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1427231 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.2 | overflow best 0.2978 last 0.2987 rows 128 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 3.4 | overflow best 0.3016 last 0.7157 rows 248 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_3_place_gp | 2.2 | overflow best 0.3142 last 0.6065 rows 101 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3889384 | ot_s81sl_leaf__t53 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (216/219 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1129837 | sle_fe_v2 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-1078387 | sle_hc1 | 1_synth | 0.5 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-1079228 | sle_hc1 | 1_synth | 0.5 | last meaningful line -0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1874403 | sle_st_a_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-1402432 | sle_stm_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_c-1286194 | sle_su_c | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (297/1303 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | abstract_exact | 14.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | pregrt_ff_hold | 12.7 | repair_TNS best 1.71161e+06 last 1.71161e+06 rows 216 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 14.0 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-1622361 | slw_sc_v2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2032935 | slw_su_c | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (347/347 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3130125 | slw_su_c | 3_3_place_gp | 1.4 | overflow best 0.1992 last 0.1992 rows 42 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 3.7 | last meaningful line 1.2 h ago (307/308 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5-1270035 | svc_hi_dsdv_svc_rs__t5 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-1991564 | svc_hi_dsdv_svc_rs__t5_att | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-2042481 | svc_lo_dsdv_svc_rs__t2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (666/666 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1284687-6865 | 1284687 | drt | 0.4 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1423263-14866 | 1423263 | drt | 0.4 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1731807-31209 | 1731807 | drt | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1765013-25423 | 1765013 | detour.otrun | 0.3 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1810141-5494 | 1810141 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934713-23314 | 1934713 | drt | 2.0 | last meaningful line 1.5 h ago (239/239 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1935857-24329 | 1935857 | drt | 2.0 | last meaningful line 1.5 h ago (233/233 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 4.1 | last meaningful line 1.2 h ago (1290/1291 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 4.1 | last meaningful line -0.0 h ago (4377/4377 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | deck_pin | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_2 | 4.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3053799-3698 | 3053799 | route | 1.5 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3377953-24131 | 3377953 | drt | 1.3 | last meaningful line 0.8 h ago (243/243 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3377955-5469 | 3377955 | drt | 1.3 | last meaningful line 0.8 h ago (240/240 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 3.3 | last meaningful line 0.0 h ago (986/986 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | otc-649452-24054 | 649452 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6263 last 0.6263 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | so_164203_short_ff5851ebc2 | so_164203_short_ff5851ebc2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | codex3-drt-ubuntu-1009775 | codex3-drt-ubuntu | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (172/172 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-3912241 | dsdv_slice_lepw_mu_LP__t2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_2_route | 4.3 | last meaningful line 0.1 h ago (251/251 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-3909768 | kv3_hg | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 3.7 | last meaningful line 2.8 h ago (317/1327 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3628139 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3763451 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2323698 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3638618 | kv3_pc | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3636210 | kv3_pc | 2_1_floorplan | 0.5 | repair_Viol best 7558 last 7558 rows 1188 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3192821 | kv3_pc_v1 | 2_1_floorplan | 0.8 | last meaningful line 0.0 h ago (1353/1353 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3525469 | kv3_pc_v1 | 2_1_floorplan | 0.6 | repair_Viol best 8515 last 8515 rows 945 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3335430 | kv3_pc_v1 | 2_1_floorplan | 0.7 | last meaningful line 0.1 h ago (1343/1343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3142719 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1e-3851309 | kv3_pv_v1e | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.8 | overflow best 0.2966 last 0.6526 rows 276 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-4158312 | ot_s81sl_leaf__t33 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-4008132 | ot_s81sl_leaf__t38 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9918 last 0.9918 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-5930 | ot_s81sl_leaf__t44 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1366/1366 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-196933 | ot_s81sl_leaf__t47 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-86470 | ot_s81sl_leaf__t56 | 2_1_floorplan | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t58-4171957 | ot_s81sl_leaf__t58 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1116/1116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t66-25216 | ot_s81sl_leaf__t66 | 2_4_floorplan_pdn | 0.1 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t70-157900 | ot_s81sl_leaf__t70 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | postcts_gate_TT | 2.4 | last meaningful line -0.0 h ago (6901/6901 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 3.5 | last meaningful line 1.2 h ago (320/321 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v2__cle312294d-2284352 | slw_fe_v2 | 3_3_place_gp | 1.4 | overflow best 0.4673 last 0.475 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 9.0 | last meaningful line 0.5 h ago (284/285 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 3.5 | last meaningful line 0.8 h ago (311/312 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_TT | 14.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 5.1 | drt_violations best 291007 last 291007 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-19432-32638 | 19432 | drt | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 1.6 | last meaningful line 0.1 h ago (1285/1285 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 4.6 | last meaningful line 4.2 h ago (245/246 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-2668782-1363 | 2668782 | route | 1.2 | last meaningful line 0.6 h ago (128/128 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 4.4 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-3006893-11005 | 3006893 | shorts.otrun | 0.9 | last meaningful line 0.8 h ago (13/13 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3257279-18699 | 3257279 | place.otrun | 0.7 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3527978-24664 | 3527978 | drt | 0.6 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3578572-19325 | 3578572 | 6_report | 3.9 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3580170-21166 | 3580170 | drt | 0.5 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3588724-25219 | 3588724 | drt | 0.5 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3612757-30789 | 3612757 | drt | 0.5 | last meaningful line 0.1 h ago (234/234 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3773458-26055 | 3773458 | drt | 0.4 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | macros_only_2 | 3.8 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_2 | 3.7 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3883342-3376 | 3883342 | drt | 0.3 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3884420-23434 | 3884420 | drt | 0.3 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3884774-23871 | 3884774 | drt | 0.3 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3885277-15609 | 3885277 | drt | 0.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3885746-5308 | 3885746 | drt | 0.3 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3886947-5014 | 3886947 | drt | 0.3 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3890231-3930 | 3890231 | drt | 0.3 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3890781-23267 | 3890781 | drt | 0.3 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3891945-22054 | 3891945 | drt | 0.3 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3892794-2941 | 3892794 | drt | 0.3 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3893683-1319 | 3893683 | drt | 0.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3943440-28920 | 3943440 | drt | 0.3 | last meaningful line 0.2 h ago (225/225 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3943441-3374 | 3943441 | drt | 0.3 | last meaningful line 0.2 h ago (229/229 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-4099269-159 | 4099269 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4168591-11268 | 4168591 | drt | 0.2 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4168597-23936 | 4168597 | drt | 0.2 | last meaningful line 0.1 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4168601-12891 | 4168601 | drt | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-4168614-9161 | 4168614 | drt | 0.2 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 3.3 | drt_violations best 8456 last 8456 rows 3 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 5.7 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_2_route | 1.5 | last meaningful line 0.2 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 2.1 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 3.4 | last meaningful line 0.5 h ago (322/323 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | postcts_gate_FF | 5.1 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | postcts_gate_TT | 5.6 | last meaningful line 0.0 h ago (801/801 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_2_route | 5.1 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (9458/9458 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 18.7 |  | NO-DATA: no log found |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 3.4 | last meaningful line 0.0 h ago (1286/1286 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 3.4 | last meaningful line 0.0 h ago (1511/1511 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 3.4 | last meaningful line 0.0 h ago (1545/1545 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 3.4 | last meaningful line 0.0 h ago (1466/1466 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 18.1 | last meaningful line 0.3 h ago (3137/3205 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q3__302.4x172.8_-15214 | kvcore-qkd_ectlk_q3__302.4x172.8_ | 4_1_cts | 0.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 29.2 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 13.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 133069 < best completed total 197382 (in-ite |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 13.0 | drt_violations best 99039 last 99039 rows 1 | before-window best 99039, window best 99039 | PROGRESS: drt_violations: active iteration at 47076 < best completed total 99039 (in-itera |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 9.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 12.9 | drt_violations best 2 last 2 rows 32 | before-window best 73112, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 19.2 | last meaningful line 0.0 h ago (2989/2989 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 21.5 | grt_hold_TNS best 1.22228e+06 last 1.22228e+06 rows 17 | before-window best 1.4166e+06, window best 1.22228e+06 | PROGRESS: grt_hold_TNS improved 13.7 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 20.5 | drt_violations best 4209 last 4209 rows 13 | before-window best 11482, window best 4209 | PROGRESS: drt_violations improved 63.3 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 19.7 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best 151001 | PROGRESS: drt_violations: active iteration at 75937 < best completed total 151001 (in-iter |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 19.1 | last meaningful line 0.3 h ago (3060/3060 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2178824-24240 | 2178824 | 5_1_grt | 1.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 19.5 | last meaningful line 0.4 h ago (629/629 lines) | PROGRESS: log still growing |  |

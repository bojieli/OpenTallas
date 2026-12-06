# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 4, 'YOUNG': 348, 'NO-DATA': 16, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 24.6 | repair_Violations best 154831 last 154944 rows 151 | before-window best 156696, window best 154831 | NO-PROGRESS: repair_Violations best 154831 vs 156696 before window: < 2 % in 2 h | REPORT-ONLY: lane-own kit (CODEX-Q decides; never  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 11.8 | last meaningful line 10.3 h ago (56/446 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 7.6 | last meaningful line 6.0 h ago (56/403 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 12.6 | last meaningful line 6.0 h ago (38452/38452 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 3.4 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q00_s2-2945928 | cbf_q00_s2 | 5_1_grt | 0.2 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | dpkit-sle_su_c-1286194 | sle_su_c | 5_1_grt | 1.8 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 5_1_grt | 7.6 | grt rounds 2 overflow 5:69327 -> 10:52195 | GRT-LABEL: DESIGN-FAIL: overflow 52195 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t3_18 | codex2-headdie-route-t3_18 | drt | 0.4 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_4 | codex2-headdie-route-t3_4 | drt | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_8 | codex2-headdie-route-t3_8 | drt | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_11 | codex2-headdie-route-t4_11 | drt | 0.0 | last meaningful line -0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_2 | codex2-headdie-route-t4_2 | drt | 1.5 | last meaningful line 0.0 h ago (749/749 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_16 | codex2-headdie-route-t5_16 | drt | 0.3 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_2 | codex2-headdie-route-t5_2 | drt | 0.3 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_23 | codex2-headdie-route-t5_23 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_25 | codex2-headdie-route-t5_25 | drt | 0.3 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_27 | codex2-headdie-route-t5_27 | drt | 0.0 | last meaningful line -0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_4 | codex2-headdie-route-t5_4 | drt | 0.2 | last meaningful line -0.0 h ago (319/319 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_8 | codex2-headdie-route-t5_8 | drt | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-2947415 | cbf_q00 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 20.4 | last meaningful line 2.3 h ago (274/1282 lines) | YOUNG: evidence 5.1 h < 6 h |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-2618218 | cbn_q01 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1348/1348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 12.3 | last meaningful line 0.5 h ago (150/150 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v6-3339294 | kv3_hgi_v6 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 1_2_yosys | 0.4 | last meaningful line 0.1 h ago (546/546 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2380182 | kv3_pc_v1 | port_bind | 0.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2703103 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8509 last 8509 rows 259 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v12-2428685 | kv3_pv_v12 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2450694 | kv3_pv_v4n | 2_1_floorplan | 0.5 | repair_Viol best 133 last 133 rows 90 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7-2320815 | kv3_pv_v7 | synth_odb_v | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (608/640 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-1717485 | ot_s81sl_leaf__t15 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.438 last 0.438 rows 32 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-2340087 | ot_s81sl_leaf__t22 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9605 last 0.9605 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1525558 | ot_s81sl_leaf__t34 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4811 last 0.4811 rows 30 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t4-1332958 | ot_s81sl_leaf__t4 | 3_3_place_gp | 1.3 | last meaningful line -0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-1650213 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.0 | last meaningful line -0.0 h ago (10/10 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.4037 last 0.4037 rows 31 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 10.4 | last meaningful line 0.3 h ago (155/155 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 5.1 | overflow best 0.3116 last 0.4822 rows 155 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-1790019 | ot_s81sl_leaf__t73 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8898 last 0.8992 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_st_a_v2__cl9f076a5c-2219367 | slw_st_a_v2 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 13.2 | last meaningful line 1.0 h ago (276/277 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 13.5 | last meaningful line 0.8 h ago (276/277 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 13.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q3__302.4x172.8_-2851036 | kvcore-qkd_ectlk_q3__302.4x172.8_ | 3_3_place_gp | 0.3 | overflow best 0.5803 last 0.5846 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 4.6 | last meaningful line 2.0 h ago (1217/1223 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-1450859-6244 | 1450859 | 6_report | 1.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | macros_only_1 | 4.3 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 4.3 | last meaningful line 4.3 h ago (1/1 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | otc-1711106-29362 | 1711106 | drt | 1.1 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-1768968-3626 | 1768968 | drt | 1.0 | last meaningful line 0.2 h ago (206/206 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1943939-5239 | 1943939 | drt | 0.9 | last meaningful line 0.2 h ago (204/204 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2217493-6423 | 2217493 | drt | 0.7 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2225206-5072 | 2225206 | drt | 0.7 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2658882-30643 | 2658882 | drt | 0.4 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3428443-11157 | 3428443 | read | 0.0 | last meaningful line -0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | route | 5.1 | last meaningful line 0.4 h ago (266/266 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 4.8 | last meaningful line 1.0 h ago (284/285 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | so_3083851_ff_56382 | so_3083851_ff_56382 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3083851_tt_56382 | so_3083851_tt_56382 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 2.9 | last meaningful line 2.8 h ago (10/10 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 4.0 | last meaningful line 3.8 h ago (10/10 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2436623 | cbn_q00 | 1_synth | 0.3 | last meaningful line -0.0 h ago (33/33 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 6_report | 9.1 | last meaningful line 0.4 h ago (32/32 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 6_report | 3.0 | last meaningful line 0.4 h ago (33/33 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1530550 | cbx_q10 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn_eshim_rx-2313493 | hd_spn_eshim_rx | 5_3_fillcell | 0.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn_wshim_rx-2684850 | hd_spn_wshim_rx | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn_wshim_tx-2672344 | hd_spn_wshim_tx | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_transit-1403972 | hd_st_n3_transit | 5_1_grt | 0.6 | last meaningful line -0.0 h ago (18/18 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_turn-2575956 | hd_st_n3_turn | 3_1_place_gp_skip_io | 0.2 | last meaningful line -0.0 h ago (22/22 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 12.1 | repair_TNS best 1.82739e+06 last 1.82739e+06 rows 1277 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3167857 | kv3_hub_Eo | 3_3_place_gp | 1.7 | overflow best 0.1844 last 0.1874 rows 66 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v3-3623586 | kv3_pc_v3 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | postcts_gate_TT | 9.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3475319 | sle_hc0 | 3_3_place_gp | 1.5 | overflow best 0.3191 last 0.3191 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2665490 | sle_hc2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (1633/1648 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | eco2-base-3348973 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 5.7 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 5.5 | last meaningful line 5.5 h ago (1/1 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 5.5 | last meaningful line 5.5 h ago (1/1 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc13 | otc-1553295-24194 | 1553295 | 2_1_floorplan | 0.6 | last meaningful line -0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1575157-22998 | 1575157 | route.otrun | 0.5 | last meaningful line 0.1 h ago (1024/1024 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | merged_3 | 2.9 | last meaningful line -0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | merged_3 | 2.9 | last meaningful line -0.0 h ago (341/341 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | merged_3 | 2.9 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | run | 2.9 | last meaningful line 2.9 h ago (1/1 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 5.4 | last meaningful line 5.4 h ago (1/1 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 5.4 | last meaningful line 5.4 h ago (1/1 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 5.4 | last meaningful line 5.4 h ago (1/1 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-1902870-15414 | 1902870 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1931100-22159 | 1931100 | parent | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 3.8 | last meaningful line 3.8 h ago (1/1 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-2985753-26133 | 2985753 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2985778-24148 | 2985778 | gen_lint_check | 0.1 | last meaningful line -0.0 h ago (90/90 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | otc-2991889-9824 | 2991889 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3013736-2128 | 3013736 | prepare.otrun | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3158208-25696 | 3158208 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3160598-32540 | 3160598 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3180877-4204 | 3180877 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3250609-28974 | 3250609 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3385814-14384 | 3385814 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (242/242 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3621064-26075 | 3621064 | deck_pin | 1.4 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3929941-5676 | 3929941 | macros_only.clip | 1.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-528819-16405 | 528819 | macros_only_0 | 3.7 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 3.6 | last meaningful line 2.7 h ago (248/249 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | macros_only_0 | 3.6 | last meaningful line -0.0 h ago (380/380 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | macros_only_0 | 3.6 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | run | 3.6 | last meaningful line 3.6 h ago (1/1 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-937189-3259 | 937189 | 5_2_route | 0.8 | drt_violations best 101945 last 101945 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 5.9 | last meaningful line 0.7 h ago (280/281 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | so_3188160_ff_12687 | so_3188160_ff_12687 | 6_report | 1.7 | last meaningful line 0.8 h ago (139/139 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_3188160_tt_12687 | so_3188160_tt_12687 | 6_report | 1.7 | last meaningful line 0.8 h ago (139/139 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t9_24 | codex2-headdie-route-t9_24 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t9_3 | codex2-headdie-route-t9_3 | drt | 0.2 | last meaningful line -0.0 h ago (438/438 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t9_7 | codex2-headdie-route-t9_7 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 9.1 | last meaningful line 1.5 h ago (279/280 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-2553290 | cbf_q01_s2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 9.4 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-2520887 | cbn_q00 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (288/290 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_LP__t2-551553 | dsdv_slice_lepe_mu_LP__t2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6412 last 0.6902 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_FF | 9.8 | last meaningful line 0.1 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 12.5 | repair_Violations best 10041 last 10041 rows 70 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 12.5 | repair_TNS best 34150.6 last 34150.6 rows 8 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2560574 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 8.2 | last meaningful line 0.8 h ago (1928/1934 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | merged_gds_drc | 5.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 6_report | 5.1 | last meaningful line -0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 5.1 | drt_violations best 28 last 28 rows 14 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | merged_gds_drc | 5.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 3.5 | repair_Remaining best 77697 last 77697 rows 12 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 1.8 | overflow best 0.3133 last 0.3922 rows 69 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-1557600 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_3_place_gp | 1.5 | overflow best 0.5518 last 0.5518 rows 4 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 1.7 | overflow best 0.3512 last 0.3512 rows 36 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1934946 | ot_s81sl_leaf__t25 | 3_3_place_gp | 1.8 | overflow best 0.2981 last 0.5487 rows 96 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t35-2422157 | ot_s81sl_leaf__t35 | 3_3_place_gp | 1.6 | overflow best 0.2989 last 0.5986 rows 70 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.8 | overflow best 0.2982 last 0.5584 rows 88 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 1.7 | overflow best 0.4817 last 0.5071 rows 27 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 5.4 | last meaningful line 2.5 h ago (67/67 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 5.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 9.1 | last meaningful line 1.0 h ago (185/185 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 9.8 | last meaningful line 0.0 h ago (1918/1918 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_FF | 9.8 | last meaningful line 0.3 h ago (2186/2186 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 9.4 | last meaningful line 1.8 h ago (284/285 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 9.4 | last meaningful line 2.0 h ago (158/158 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 9.4 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 7.9 | last meaningful line 1.8 h ago (157/157 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 8.9 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 5_1_grt | 4.7 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvcore-qkd_ectlk_q3__216x172.8_-2825622 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.5 | overflow best 0.3078 last 0.629 rows 172 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 2.2 | last meaningful line 2.0 h ago (90/90 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-1385214-15379 | 1385214 | drt | 0.5 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 4.2 | last meaningful line 4.0 h ago (90/90 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-1533500-31383 | 1533500 | drt | 0.5 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1711776-24857 | 1711776 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1817394-14496 | 1817394 | drt | 0.4 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1862025-5598 | 1862025 | drt | 0.3 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1899829-6734 | 1899829 | drt | 0.3 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2022509-12326 | 2022509 | drt | 0.3 | last meaningful line 0.1 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2057378-2366 | 2057378 | drt | 0.3 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 1.8 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2218698-17883 | 2218698 | drt | 0.2 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2509895-29760 | 2509895 | drt | 0.2 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2509942-19393 | 2509942 | drt | 0.2 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2515555-24065 | 2515555 | drt | 0.2 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2517798-8824 | 2517798 | drt | 0.2 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2517799-18572 | 2517799 | drt | 0.2 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2520792-15877 | 2520792 | drt | 0.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2521182-18833 | 2521182 | drt | 0.2 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2521588-9591 | 2521588 | drt | 0.2 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2522186-14954 | 2522186 | drt | 0.2 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2523073-16655 | 2523073 | drt | 0.2 | last meaningful line -0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2523791-19638 | 2523791 | drt | 0.2 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2524281-30452 | 2524281 | drt | 0.2 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2524610-18665 | 2524610 | drt | 0.2 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2524793-8321 | 2524793 | drt | 0.2 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2525459-6742 | 2525459 | drt | 0.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2535344-26557 | 2535344 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2547941-3326 | 2547941 | drt | 0.1 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2603161-27394 | 2603161 | drt | 0.1 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2633765-9275 | 2633765 | drt | 1.6 | last meaningful line -0.0 h ago (894/894 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2636793-27083 | 2636793 | drt | 1.6 | last meaningful line 0.0 h ago (819/819 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2639305-8084 | 2639305 | drt | 1.6 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 1.6 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 1.6 | last meaningful line 0.1 h ago (540/540 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2643412-13513 | 2643412 | drt | 1.6 | last meaningful line -0.0 h ago (760/760 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2649251-21411 | 2649251 | drt | 1.6 | last meaningful line 0.1 h ago (288/288 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2652771-6424 | 2652771 | drt | 1.6 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2655211-27655 | 2655211 | drt | 1.6 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2657257-18207 | 2657257 | drt | 1.6 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-2787374-8115 | 2787374 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2789143-6134 | 2789143 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-291412-5959 | 291412 | gen_lint_yosys | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3005992-11636 | 3005992 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3150488-22105 | 3150488 | drt | 1.4 | last meaningful line 0.1 h ago (292/292 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 1.3 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3377452-20579 | 3377452 | drt | 1.3 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3377689-26161 | 3377689 | drt | 1.3 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3378900-29161 | 3378900 | drt | 1.3 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 1.3 | last meaningful line 0.1 h ago (513/513 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3381545-15979 | 3381545 | drt | 1.3 | last meaningful line -0.0 h ago (571/571 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 0.9 | last meaningful line 0.1 h ago (235/235 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3941431-14975 | 3941431 | resume.otrun | 1.1 | last meaningful line 1.0 h ago (15/15 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 2.6 | last meaningful line 0.1 h ago (742/742 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 2.6 | last meaningful line 0.1 h ago (1129/1129 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 2.6 | last meaningful line 0.0 h ago (822/822 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 2.6 | last meaningful line 0.2 h ago (638/638 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-595930-1060 | 595930 | drt | 0.8 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-704548-17384 | 704548 | drt | 0.7 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-827318-15582 | 827318 | drt | 0.7 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-831898-23789 | 831898 | drt | 0.7 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-835389-30487 | 835389 | drt | 0.7 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-838246-14590 | 838246 | drt | 0.7 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-841514-28307 | 841514 | drt | 0.7 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-849868-3544 | 849868 | drt | 0.7 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-849948-25002 | 849948 | drt | 0.7 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-852256-19032 | 852256 | drt | 0.7 | last meaningful line 0.1 h ago (229/229 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-853316-28725 | 853316 | drt | 0.7 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-854116-20664 | 854116 | drt | 0.7 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-854370-31017 | 854370 | drt | 0.7 | last meaningful line 0.1 h ago (229/229 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-854384-22731 | 854384 | drt | 0.7 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-856321-18725 | 856321 | drt | 0.7 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-856643-2347 | 856643 | drt | 0.7 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 0.7 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-857548-19920 | 857548 | drt | 0.7 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-857676-9075 | 857676 | drt | 0.7 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-858294-6456 | 858294 | drt | 0.7 | last meaningful line -0.0 h ago (329/329 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-884102-7153 | 884102 | drt | 0.6 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 0.6 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1361277 | codex3-drt-ubuntu | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (270/1274 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2609936 | cbf_q00_s2 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3272860 | cbf_q01_s2 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (7598/7598 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 16.2 | last meaningful line 1.2 h ago (295/296 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_3_fillcell | 15.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 6_report | 13.7 | last meaningful line -0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_3_fillcell | 13.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (1160/1160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-3769225 | col_h9_r2__t1 | 3_3_place_gp | 0.6 | overflow best 0.4468 last 0.4468 rows 25 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-782055 | hd_lep0N | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-906106 | hd_lep0N_w | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 3_1_place_gp_skip_io | 2.0 | overflow best 0.1775 last 0.1775 rows 43 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-348625 | kv3_pc_v1 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-171288 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8514 last 8514 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-1851308 | kv3_pv | 3_3_place_gp | 1.5 | overflow best 0.5901 last 0.5901 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-4101217 | ot_s81sl_leaf__t10 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 2.3 | overflow best 0.3048 last 0.5955 rows 59 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 2.8 | overflow best 0.3008 last 0.4164 rows 78 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1427231 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.7 | overflow best 0.2978 last 0.3693 rows 80 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.9 | overflow best 0.3016 last 0.5318 rows 205 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.7 | overflow best 0.3185 last 0.5976 rows 59 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-3889384 | ot_s81sl_leaf__t53 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-1078387 | sle_hc1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-1079228 | sle_hc1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (161/161 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | generate_abstract | 13.6 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | pregrt_ff_hold | 12.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 13.5 | last meaningful line 0.4 h ago (289/290 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3130125 | slw_su_c | 3_3_place_gp | 0.9 | overflow best 0.5566 last 0.5566 rows 3 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 3.2 | last meaningful line 1.2 h ago (305/306 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1073941-5182 | 1073941 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934713-23314 | 1934713 | drt | 1.5 | last meaningful line 1.0 h ago (239/239 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-1935857-24329 | 1935857 | drt | 1.5 | last meaningful line 1.0 h ago (233/233 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-234100-18407 | 234100 | drt | 0.4 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-262968-15361 | 262968 | drt | 0.3 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 3.6 | last meaningful line 0.7 h ago (1290/1291 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-26915-12921 | 26915 | drt | 0.4 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 3.6 | last meaningful line -0.0 h ago (3834/3834 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_2 | 3.5 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_2 | 3.5 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3053799-3698 | 3053799 | route | 1.0 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 3.4 | last meaningful line 3.0 h ago (202/211 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-3377953-24131 | 3377953 | drt | 0.8 | last meaningful line 0.3 h ago (243/243 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3377955-5469 | 3377955 | drt | 0.8 | last meaningful line 0.3 h ago (240/240 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 2.8 | last meaningful line 0.0 h ago (820/820 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | otc-649452-24054 | 649452 | 1_synth | 0.2 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-769843-11626 | 769843 | inspect.otrun | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-95821-7035 | 95821 | drt | 0.4 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_164203_ff_76605 | so_164203_ff_76605 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | so_164203_tt_76605 | so_164203_tt_76605 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | codex3-drt-ubuntu-1009775 | codex3-drt-ubuntu | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (172/172 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-3912241 | dsdv_slice_lepw_mu_LP__t2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_2_route | 4.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-3909768 | kv3_hg | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (272/272 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 3.5 | last meaningful line 2.5 h ago (317/1326 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3628139 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (488/488 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v5-3763451 | kv3_hgi_v5 | 2_1_floorplan | 0.2 | repair_Viol best 1096 last 1096 rows 707 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2323698 | kv3_hub_Wi | 2_1_floorplan | 1.1 | last meaningful line 0.5 h ago (1414/1414 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3638618 | kv3_pc | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3636210 | kv3_pc | port_bind | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-3192821 | kv3_pc_v1 | 2_1_floorplan | 0.5 | repair_Viol best 8514 last 8514 rows 923 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3525469 | kv3_pc_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3335430 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8507 last 8507 rows 293 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-3142719 | kv3_pc_v1 | 2_1_floorplan | 0.6 | repair_Viol best 8517 last 8517 rows 1224 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1e-3851309 | kv3_pv_v1e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 2.6 | overflow best 0.2966 last 0.3555 rows 260 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-4008132 | ot_s81sl_leaf__t38 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (290/290 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | postcts_gate_TT | 2.2 | last meaningful line 0.1 h ago (593/593 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 3.2 | last meaningful line 1.0 h ago (320/321 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v2__cle312294d-2284352 | slw_fe_v2 | 3_3_place_gp | 1.1 | last meaningful line -0.0 h ago (203/203 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 8.8 | last meaningful line 0.4 h ago (282/283 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 3.3 | last meaningful line 1.0 h ago (309/310 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_FF | 14.2 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 4.9 | last meaningful line 0.8 h ago (300/301 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 1.3 | last meaningful line 0.0 h ago (958/958 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2178824-24240 | 2178824 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (167/167 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 4.4 | last meaningful line 4.0 h ago (245/246 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-2642401-12310 | 2642401 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2668782-1363 | 2668782 | route | 0.9 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 4.1 | last meaningful line 0.2 h ago (275/275 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | otc-3006893-11005 | 3006893 | shorts.otrun | 0.7 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3257279-18699 | 3257279 | place.otrun | 0.5 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3394675-14424 | 3394675 | drt | 0.4 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3527978-24664 | 3527978 | drt | 0.3 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3578572-19325 | 3578572 | chain-launch | 3.6 | last meaningful line 0.1 h ago (852/852 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-3580170-21166 | 3580170 | drt | 0.3 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3588724-25219 | 3588724 | drt | 0.3 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3609827-6627 | 3609827 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3612757-30789 | 3612757 | drt | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3770939-4617 | 3770939 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3773458-26055 | 3773458 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | deck_pin | 3.5 | last meaningful line 3.5 h ago (1/1 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_2 | 3.5 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3883342-3376 | 3883342 | drt | 0.1 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3884420-23434 | 3884420 | drt | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3884774-23871 | 3884774 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3885277-15609 | 3885277 | drt | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3885746-5308 | 3885746 | drt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3886947-5014 | 3886947 | drt | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3887810-12119 | 3887810 | drt | 0.1 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3890231-3930 | 3890231 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3890781-23267 | 3890781 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3891945-22054 | 3891945 | drt | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3892794-2941 | 3892794 | drt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3893683-1319 | 3893683 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3943440-28920 | 3943440 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3943441-3374 | 3943441 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3957050-13004 | 3957050 | repair.otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3990192-9356 | 3990192 | applied | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4008598-30941 | 4008598 | merge | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 3.1 | drt_violations best 12822 last 12822 rows 2 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 5.5 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_regionwide_legal_tiles_plan | tiles_regionwide_legal_tiles_plan | plan | 1.3 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 1.8 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 2.9 | last meaningful line 0.2 h ago (320/321 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | postcts_gate_TT | 4.6 | last meaningful line 0.1 h ago (403/403 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | postcts_gate_TT | 5.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_2_route | 4.6 | last meaningful line 0.0 h ago (274/275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 5.0 | last meaningful line 0.5 h ago (9342/9342 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 18.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 2.9 | last meaningful line 0.0 h ago (1048/1048 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 2.9 | last meaningful line 0.0 h ago (1223/1223 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 2.9 | last meaningful line 0.0 h ago (1221/1221 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 2.9 | last meaningful line 0.0 h ago (1332/1332 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 2.9 | last meaningful line 0.0 h ago (1188/1188 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 17.6 | last meaningful line 1.0 h ago (3137/3154 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 28.7 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 12.7 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 133069 < best completed total 197382 (in-ite |  |
| epyc13 | otc-1671171-4158 | 1671171 | w_0 | 13.0 | last meaningful line 1.5 h ago (797/797 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 12.7 | last meaningful line 1.0 h ago (797/797 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 12.2 | drt_violations best 99039 last 99039 rows 1 | before-window best 99039, window best 99039 | PROGRESS: drt_violations: active iteration at 56188 < best completed total 99039 (in-itera |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | pregrt_ff_hold | 8.3 | repair_TNS best 0 last 0 rows 193 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 12.1 | drt_violations best 3 last 3 rows 27 | before-window best 73112, window best 3 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 18.4 | repair_TNS best 335.981 last 335.981 rows 3 | before-window best 370.545, window best 335.981 | PROGRESS: repair_TNS improved 9.3 % in window |  |
| epyc8 | codex3-drt-ubuntu-1360140 | codex3-drt-ubuntu | 5_1_grt | 1.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 15.8 | last meaningful line 1.0 h ago (292/293 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 21.0 | grt_hold_TNS best 1.23363e+06 last 1.23363e+06 rows 16 | before-window best 1.4166e+06, window best 1.23363e+06 | PROGRESS: grt_hold_TNS improved 12.9 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 20.2 | drt_violations best 5017 last 5017 rows 12 | before-window best 11898, window best 5017 | PROGRESS: drt_violations improved 57.8 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 19.4 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best 151001 | PROGRESS: drt_violations: active iteration at 75937 < best completed total 151001 (in-iter |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 18.9 | last meaningful line 0.0 h ago (3060/3060 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 19.2 | last meaningful line 0.2 h ago (629/629 lines) | PROGRESS: log still growing |  |

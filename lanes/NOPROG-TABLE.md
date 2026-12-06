# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 4, 'YOUNG': 275, 'NO-DATA': 14, 'PROGRESS': 21}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 10.8 | last meaningful line 9.3 h ago (56/444 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 20.2 | drt_violations best 920 last 920 rows 12 | before-window best 151586, window best 920 | R5 iteration 10 report: 1427 of  | DRT-BOX-STALL: iteration 10 report: 1427 of 1488 markers inside one 100 um box at x700 y50 (> 1 | REPORTED (cancel next pass) |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 2.4 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q00_s2-1350985 | cbf_q00_s2 | 5_1_grt | 0.7 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 19.0 | grt rounds 2 overflow 5:56617 -> 10:51395 | GRT-LABEL: DESIGN-FAIL: overflow 51395 at round 10 > 1000 |  |
| epyc8 | dpkit-sle_su_c-1286194 | sle_su_c | 5_1_grt | 0.8 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 3.9 | last meaningful line 0.0 h ago (1244/1244 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 3.4 | last meaningful line 0.1 h ago (1166/1166 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_21 | codex2-headdie-route-t2_21 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_27 | codex2-headdie-route-t2_27 | drt | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_7 | codex2-headdie-route-t2_7 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_3 | codex2-headdie-route-t3_3 | drt | 1.3 | last meaningful line 0.0 h ago (801/801 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_18 | codex2-headdie-route-t4_18 | drt | 0.1 | last meaningful line -0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_2 | codex2-headdie-route-t4_2 | drt | 0.5 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_21 | codex2-headdie-route-t4_21 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_23 | codex2-headdie-route-t4_23 | drt | 0.4 | last meaningful line 0.0 h ago (476/476 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_6 | codex2-headdie-route-t4_6 | drt | 0.2 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t5_10 | codex2-headdie-route-t5_10 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 19.4 | last meaningful line 1.3 h ago (274/1280 lines) | YOUNG: evidence 4.1 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | postcts_gate_TT | 11.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (286/559 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-1717485 | ot_s81sl_leaf__t15 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1525558 | ot_s81sl_leaf__t34 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t4-1332958 | ot_s81sl_leaf__t4 | 2_2_floorplan_macro | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-1650213 | ot_s81sl_leaf__t5 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1645944 | ot_s81sl_leaf__t54 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | postcts_gate_FF | 9.4 | last meaningful line 0.2 h ago (57065/57065 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 4.1 | overflow best 0.3116 last 0.5975 rows 102 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 12.2 | last meaningful line 0.5 h ago (274/275 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 12.5 | last meaningful line 1.3 h ago (272/273 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 12.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (1217/1221 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-1280614-2415 | 1280614 | drt | 0.4 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1450859-6244 | 1450859 | 5_3_fillcell | 0.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1453130-15616 | 1453130 | reroute.otrun | 0.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 3.3 | last meaningful line 3.3 h ago (1/1 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | macros_only_1 | 3.3 |  | NO-DATA: empty log |  |
| epyc10 | otc-1699014-16629 | 1699014 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1700562-25276 | 1700562 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1711106-29362 | 1711106 | drt | 0.1 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1711139-22376 | 1711139 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1735397-28536 | 1735397 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1765785-16080 | 1765785 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1768968-3626 | 1768968 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1770856-12621 | 1770856 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 9.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3817865-27098 | 3817865 | native_import | 1.7 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | route | 4.1 | last meaningful line 0.3 h ago (260/260 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-612863-12367 | 612863 | drt | 0.8 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-850918-3783 | 850918 | drt | 0.6 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-873738-30963 | 873738 | drt | 0.6 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 3.8 | last meaningful line 1.5 h ago (282/283 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | svc-arrival-r2-reset-site-1206 | svc-arrival-r2-reset-site | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 1.9 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 3.0 | last meaningful line 2.8 h ago (10/10 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 6_report | 8.1 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 6_report | 2.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 11.1 | repair_TNS best 2.16307e+06 last 2.16307e+06 rows 938 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3167857 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v3-3623586 | kv3_pc_v3 | 1_synth | 0.4 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (2049/2064 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3475319 | sle_hc0 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 5_1_grt | 7.3 | last meaningful line 0.2 h ago (329/393 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | eco2-base-3348973 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 4.8 | last meaningful line 4.8 h ago (1/1 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 4.7 | last meaningful line 4.7 h ago (1/1 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 4.7 | last meaningful line 4.7 h ago (1/1 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-127431-31530 | 127431 | witness_parent | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 4.7 | last meaningful line 4.7 h ago (1/1 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 4.6 | last meaningful line 4.6 h ago (1/1 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 4.6 | last meaningful line 4.6 h ago (1/1 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 4.5 | last meaningful line 4.5 h ago (1/1 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 4.5 | last meaningful line 4.5 h ago (1/1 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | merged_2 | 1.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | merged_2 | 1.9 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | merged_2 | 1.9 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | run | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 12.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 4.4 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 4.4 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 4.4 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-1907720-25639 | 1907720 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-230775-23833 | 230775 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 6_report | 11.2 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-3150313-18222 | 3150313 | gen_lint_yosys | 0.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3153804-5240 | 3153804 | gen_lint_yosys | 0.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3161648-4911 | 3161648 | gen_lint_yosys | 0.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3161971-7311 | 3161971 | gen_lint_yosys | 0.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3461404-8390 | 3461404 | deck_pin | 0.5 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3462751-13279 | 3462751 | macros_only_0 | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-3621064-26075 | 3621064 | parent | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3659348-17466 | 3659348 | gen_lint_yosys | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3929941-5676 | 3929941 | core_kv3_head_eighth_e6 | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4192632-10914 | 4192632 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | deck_pin | 2.7 | last meaningful line 2.7 h ago (1/1 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 2.6 | last meaningful line 1.7 h ago (248/249 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | merged_3 | 2.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | run | 2.6 | last meaningful line 2.6 h ago (1/1 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | run | 2.6 | last meaningful line 2.6 h ago (1/1 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 4.9 | last meaningful line 4.9 h ago (1/1 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 4.9 | last meaningful line 0.8 h ago (276/277 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | so_3188160_ff_12687 | so_3188160_ff_12687 | 6_report | 0.7 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_3188160_tt_12687 | so_3188160_tt_12687 | 6_report | 0.7 | last meaningful line 0.3 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_4 | codex2-headdie-route-t7_4 | drt | 0.6 | last meaningful line 0.0 h ago (942/942 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_8 | codex2-headdie-route-t7_8 | drt | 0.3 | last meaningful line 0.0 h ago (897/897 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t8_15 | codex2-headdie-route-t8_15 | drt | 0.1 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t8_19 | codex2-headdie-route-t8_19 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 11.5 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 8.3 | last meaningful line 0.7 h ago (279/280 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 8.6 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-2520887 | cbn_q00 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (164/164 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_LP__t2-551553 | dsdv_slice_lepe_mu_LP__t2 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_TT | 9.0 | last meaningful line 0.2 h ago (3070/3070 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 11.8 | repair_Violations best 14458 last 14458 rows 22 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 11.7 | repair_TNS best 10229.8 last 10229.8 rows 499 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (1928/1934 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | merged_gds_drc | 4.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 5_2_route | 4.3 | drt_violations best 39 last 39 rows 6 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 4.3 | drt_violations best 62 last 62 rows 11 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 6_report | 4.3 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 5_1_grt | 2.7 | last meaningful line 0.2 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_3_place_gp | 1.1 | overflow best 0.7089 last 0.7089 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_3_place_gp | 0.8 | last meaningful line 0.2 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (448/448 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1934946 | ot_s81sl_leaf__t25 | 3_3_place_gp | 1.1 | overflow best 0.3068 last 0.3068 rows 38 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t35-2422157 | ot_s81sl_leaf__t35 | 3_3_place_gp | 0.9 | overflow best 0.6271 last 0.631 rows 11 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.0 | overflow best 0.5756 last 0.5756 rows 25 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_3_place_gp | 0.9 | last meaningful line 0.2 h ago (243/243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 4.7 | last meaningful line 1.8 h ago (67/67 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 4.7 | last meaningful line 1.8 h ago (80/80 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 8.4 | last meaningful line 0.5 h ago (184/184 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 9.1 | last meaningful line 0.1 h ago (1899/1899 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | pregrt_ff_hold | 7.6 | repair_TNS best 20193.2 last 20193.2 rows 1346 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_FF | 9.1 | last meaningful line 0.3 h ago (999/999 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 8.6 | last meaningful line 1.0 h ago (284/285 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 8.6 | last meaningful line 1.2 h ago (158/158 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 8.6 | last meaningful line 0.2 h ago (152/152 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 7.2 | last meaningful line 1.0 h ago (157/157 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 8.2 | last meaningful line 0.2 h ago (151/151 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | kvcore-qkd_ectlk_q3__216x172.8_-2825622 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.8 | overflow best 0.3122 last 0.542 rows 85 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 1.4 | last meaningful line 1.3 h ago (90/90 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 3.4 | last meaningful line 3.3 h ago (90/90 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1710627-28583 | 1710627 | drt | 1.2 | last meaningful line 0.0 h ago (730/730 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1801156-14360 | 1801156 | drt | 1.1 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1970431-11845 | 1970431 | drt | 1.1 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-2037251-14410 | 2037251 | drt | 1.0 | last meaningful line 0.1 h ago (294/294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-204867-26941 | 204867 | drt | 0.2 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 1.0 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2426110-31971 | 2426110 | drt | 0.9 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2426445-6976 | 2426445 | drt | 0.9 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2633765-9275 | 2633765 | drt | 0.8 | last meaningful line 0.1 h ago (282/282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2636793-27083 | 2636793 | drt | 0.8 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2639305-8084 | 2639305 | drt | 0.8 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 0.8 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 0.8 | last meaningful line 0.1 h ago (434/434 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2642772-14946 | 2642772 | drt | 0.8 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2643412-13513 | 2643412 | drt | 0.8 | last meaningful line 0.1 h ago (279/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2645023-8095 | 2645023 | drt | 0.8 | last meaningful line 0.1 h ago (275/275 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2647455-28875 | 2647455 | drt | 0.8 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2649251-21411 | 2649251 | drt | 0.8 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2650499-12892 | 2650499 | drt | 0.8 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2652141-11703 | 2652141 | drt | 0.8 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2652771-6424 | 2652771 | drt | 0.8 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2653670-6963 | 2653670 | drt | 0.8 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2655211-27655 | 2655211 | drt | 0.8 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2655814-11289 | 2655814 | drt | 0.8 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2656677-18205 | 2656677 | drt | 0.8 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2657257-18207 | 2657257 | drt | 0.8 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2901296-31862 | 2901296 | drt | 0.7 | last meaningful line 0.1 h ago (285/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-291412-5959 | 291412 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2925641-26054 | 2925641 | drt | 0.7 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3023354-32048 | 3023354 | drt | 0.7 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (148/148 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3150488-22105 | 3150488 | drt | 0.7 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3203811-2249 | 3203811 | drt | 0.6 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3372710-7268 | 3372710 | drt | 0.6 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 0.6 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3377452-20579 | 3377452 | drt | 0.6 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3377689-26161 | 3377689 | drt | 0.6 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3378900-29161 | 3378900 | drt | 0.6 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 0.6 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3380905-7018 | 3380905 | drt | 0.6 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3381288-6402 | 3381288 | drt | 0.6 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3381545-15979 | 3381545 | drt | 0.6 | last meaningful line 0.1 h ago (234/234 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-3382186-22608 | 3382186 | drt | 0.6 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-382952-29922 | 382952 | drt | 0.1 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3927403-24453 | 3927403 | drt | 0.4 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3941431-14975 | 3941431 | resume.otrun | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 1.9 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 1.9 | last meaningful line 0.0 h ago (1013/1013 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 1.8 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 1.8 | last meaningful line 0.1 h ago (634/634 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-595930-1060 | 595930 | drt | 0.0 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1360140 | codex3-drt-ubuntu | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5310/5310 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1361277 | codex3-drt-ubuntu | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5267/5267 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2609936 | cbf_q00_s2 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1324379 | cbf_q01_s2 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-931774 | cbn_q00 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (281/1287 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7170/7170 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 15.2 | last meaningful line 1.2 h ago (293/294 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | abstract_exact | 14.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1851308 | kv3_pv | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3821403 | ot_s81sl_kv_leaf__t5 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2893511 | ot_s81sl_leaf__t10 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (6821/6821 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.3 | last meaningful line 0.3 h ago (350/350 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-1279418 | ot_s81sl_leaf__t21 | 3_3_place_gp | 0.8 | overflow best 0.593 last 0.5941 rows 12 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-1439538 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.7 | overflow best 0.3396 last 0.3396 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.8 | overflow best 0.47 last 0.473 rows 24 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-1307781 | ot_s81sl_leaf__t39 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1427231 | ot_s81sl_leaf__t44 | 3_3_place_gp | 0.7 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.9 | overflow best 0.3016 last 0.6611 rows 112 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2893366 | ot_s81sl_leaf__t53 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (6669/6669 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t59-1619238 | ot_s81sl_leaf__t59 | 3_2_place_iop | 0.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 14.8 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 11.2 | repair_TNS best 26897.3 last 26897.3 rows 2803 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 20.0 | grt_hold_TNS best 1.26605e+06 last 1.26605e+06 rows 14 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 12.5 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 2.2 | last meaningful line 0.3 h ago (304/304 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-1934713-23314 | 1934713 | drt | 0.5 | last meaningful line 0.2 h ago (239/239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1935857-24329 | 1935857 | drt | 0.5 | last meaningful line 0.2 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2170453-13009 | 2170453 | drt | 0.4 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2290374-16809 | 2290374 | drt | 0.3 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (1281/1281 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 2.6 | last meaningful line -0.0 h ago (2837/2837 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | deck_pin | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_1 | 2.5 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2924719-10324 | 2924719 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2954753-25978 | 2954753 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2972048-26458 | 2972048 | gen_lint_check | 0.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2972440-7018 | 2972440 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2988081-30295 | 2988081 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 2.4 | last meaningful line 2.0 h ago (202/209 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 1.8 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | so_1325255_short_09b931e5b9 | so_1325255_short_09b931e5b9 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2692081_pg_27722 | so_2692081_pg_27722 | timing.otrun | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_htree_legal_coarse_tiles_plan | tiles_htree_legal_coarse_tiles_plan | plan | 1.9 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | codex3-drt-ubuntu-1009775 | codex3-drt-ubuntu | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (8163/8163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 6.6 | last meaningful line 5.0 h ago (56/71 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (269/1291 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (317/1325 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-1790994 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 2755 last 2755 rows 675 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2323698 | kv3_hub_Wi | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.6 | overflow best 0.3012 last 0.3051 rows 127 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-1891416 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.4 | overflow best 0.6486 last 0.6493 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (1312/1772 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 2.2 | last meaningful line 0.8 h ago (318/319 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v2__cle312294d-2284352 | slw_fe_v2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 7.8 | last meaningful line 0.3 h ago (274/275 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 2.3 | last meaningful line 0.5 h ago (307/308 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | hat_gate_after_TT | 13.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1131090-5335 | 1131090 | setup-witness.client | 1.1 | last meaningful line 0.8 h ago (8/8 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 3.9 | last meaningful line 0.8 h ago (296/297 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-1964624-28345 | 1964624 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2027942-12590 | 2027942 | drt | 0.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2034527-20180 | 2034527 | route | 0.3 | last meaningful line 0.0 h ago (681/681 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2178824-24240 | 2178824 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2217677-20227 | 2217677 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2320393-20015 | 2320393 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2437971-24562 | 2437971 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2476369-13515 | 2476369 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2486778-30387 | 2486778 | metal_region_my_t2527.otrun | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 3.4 | last meaningful line 3.0 h ago (245/246 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 3.1 | last meaningful line 0.2 h ago (269/269 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3578572-19325 | 3578572 | 5_2_route | 2.6 | drt_violations best 63 last 63 rows 5 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | deck_pin | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_1 | 2.5 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 2.1 | drt_violations best 47006 last 47006 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 4.5 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | prd-b0gap_hold_eco_1206-i1-2078596 | b0gap_hold_eco_1206-i1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_regionwide_legal_tiles_plan | tiles_regionwide_legal_tiles_plan | plan | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 0.8 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (312/313 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_1_grt | 3.6 | last meaningful line 0.2 h ago (294/899 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | postcts_gate_TT | 3.6 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (9289/9289 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 17.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 1.9 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3615648-28980 | 3615648 | drt | 1.9 | last meaningful line 0.0 h ago (731/731 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 1.9 | last meaningful line 0.0 h ago (614/614 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3625414-24822 | 3625414 | drt | 1.9 | last meaningful line 0.0 h ago (754/754 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3639392-7173 | 3639392 | drt | 1.9 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 1.9 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 1.9 | last meaningful line 0.0 h ago (620/620 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3658711-27836 | 3658711 | drt | 1.9 | last meaningful line 0.0 h ago (1063/1063 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 1.9 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 5_1_grt | 3.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 11.5 | last meaningful line 4.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 11.7 | last meaningful line 4.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 16.6 | last meaningful line 0.1 h ago (3137/3137 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 27.7 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 11.7 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 170041 < best completed total 197382 (in-ite |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 11.7 | last meaningful line 0.2 h ago (797/797 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 11.4 | drt_violations best 10 last 10 rows 19 | before-window best 73112, window best 10 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 17.7 | last meaningful line 0.1 h ago (2958/2958 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 14.8 | drt_violations best 6501 last 6501 rows 3 | before-window best 54646, window best 6501 | PROGRESS: drt_violations improved 88.1 % in window |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 12.7 | drt_violations best 5138 last 5138 rows 2 | before-window best 48246, window best 5138 | PROGRESS: drt_violations improved 89.4 % in window |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 12.6 | drt_violations best 4702 last 4702 rows 2 | before-window best 35120, window best 4702 | PROGRESS: drt_violations improved 86.6 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 4_2_tapbal_grt | 2.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 12.6 | drt_violations best 56 last 56 rows 6 | before-window best 89124, window best 56 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 19.2 | drt_violations best 5017 last 5017 rows 12 | before-window best 13107, window best 5017 | PROGRESS: drt_violations improved 61.7 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 23.6 | repair_Violations best 154831 last 154944 rows 151 | before-window best 176182, window best 154831 | PROGRESS: repair_Violations improved 12.1 % in window |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 18.4 | drt_violations best 151001 last 151001 rows 1 | before-window best 151001, window best 151001 | PROGRESS: drt_violations: active iteration at 83962 < best completed total 151001 (in-iter |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 11.6 | last meaningful line 5.0 h ago (38452/38452 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 17.9 | repair_TNS best 777.936 last 777.936 rows 13 | before-window best 1135.34, window best 777.936 | PROGRESS: repair_TNS improved 31.5 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 18.2 | last meaningful line 0.2 h ago (623/623 lines) | PROGRESS: log still growing |  |

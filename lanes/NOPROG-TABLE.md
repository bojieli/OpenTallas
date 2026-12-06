# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 12:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 4, 'YOUNG': 252, 'NO-DATA': 13, 'PROGRESS': 26}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 10.3 | last meaningful line 8.8 h ago (56/442 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.9 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | dpkit-cbf_q00_s2-1350985 | cbf_q00_s2 | 5_1_grt | 0.2 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 18.5 | grt rounds 2 overflow 5:56617 -> 10:51395 | GRT-LABEL: DESIGN-FAIL: overflow 51395 at round 10 > 1000 |  |
| epyc8 | dpkit-sle_su_c-1286194 | sle_su_c | 5_1_grt | 0.3 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 3.8 | last meaningful line 0.0 h ago (1248/1248 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | shorts | 4.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 3.4 | last meaningful line 0.0 h ago (1122/1122 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t29_7 | codex2-headdie-route-t29_7 | drt | 0.1 | last meaningful line -0.0 h ago (474/474 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 2.8 | last meaningful line 0.0 h ago (904/904 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_10 | codex2-headdie-route-t2_10 | drt | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_1 | codex2-headdie-route-t3_1 | drt | 2.0 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_3 | codex2-headdie-route-t3_3 | drt | 0.8 | last meaningful line 0.0 h ago (684/684 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_9 | codex2-headdie-route-t3_9 | drt | 0.3 | last meaningful line 0.0 h ago (662/662 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_10 | codex2-headdie-route-t4_10 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t4_12 | codex2-headdie-route-t4_12 | drt | 0.2 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 18.9 | last meaningful line 0.8 h ago (274/1279 lines) | YOUNG: evidence 3.6 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | hat_gate_after_FF | 10.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | postcts_gate_FF | 8.9 | last meaningful line 0.0 h ago (1250/1250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 3.6 | overflow best 0.3151 last 0.5413 rows 64 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 11.7 | last meaningful line 0.8 h ago (272/273 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 12.0 | last meaningful line 0.8 h ago (272/273 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 11.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (1217/1220 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-220714-26995 | 220714 | drt | 0.7 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-2518131-21947 | 2518131 | pg_check | 2.1 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2779331-32028 | 2779331 | drt | 2.0 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3817865-27098 | 3817865 | native_import | 1.2 | last meaningful line 0.5 h ago (127/127 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | route | 3.6 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-612863-12367 | 612863 | drt | 0.3 | last meaningful line 0.1 h ago (196/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 11.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-789132-24258 | 789132 | drt | 0.2 | last meaningful line 0.1 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-850918-3783 | 850918 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-873738-30963 | 873738 | drt | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 3.3 | last meaningful line 1.0 h ago (281/281 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 1.4 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 2.5 | last meaningful line 2.3 h ago (10/10 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | ap-render-05fb100bbc59-3472706 | ap-render-05fb100bbc59 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_3_fillcell | 7.6 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 10.6 | repair_TNS best 2.32417e+06 last 2.32417e+06 rows 776 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Eo-3167857 | kv3_hub_Eo | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3475319 | sle_hc0 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 5_1_grt | 6.8 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-base-3348973 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 4.3 | last meaningful line 4.3 h ago (1/1 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 4.2 | last meaningful line 4.2 h ago (1/1 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-1159358-9681 | 1159358 | extract | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 4.2 | last meaningful line 4.2 h ago (1/1 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 4.2 | last meaningful line 4.2 h ago (1/1 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 4.1 | last meaningful line 4.1 h ago (1/1 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 4.1 | last meaningful line 4.1 h ago (1/1 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | merged_1 | 1.4 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | merged_2 | 1.4 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | merged_1 | 1.4 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | merged_1 | 1.4 | last meaningful line 0.0 h ago (1271/1271 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 11.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1907720-25639 | 1907720 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2223595-31665 | 2223595 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 6_report | 10.7 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2826764-2748 | 2826764 | 6_report | 0.5 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 2.3 | last meaningful line 2.3 h ago (1/1 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3150313-18222 | 3150313 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3153804-5240 | 3153804 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3156944-3862 | 3156944 | fresh | 0.2 | last meaningful line 0.2 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3161648-4911 | 3161648 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3161971-7311 | 3161971 | gen_lint_yosys | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3312774-6221 | 3312774 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3461404-8390 | 3461404 | core_kv3_head_eighth_e6 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3462751-13279 | 3462751 | core_kv3_head_eighth_e2 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | merged_2 | 2.2 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 2.1 | last meaningful line 1.3 h ago (248/249 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | deck_pin | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | run | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | run | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 4.4 | last meaningful line 4.4 h ago (1/1 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 4.4 | last meaningful line 0.5 h ago (274/275 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | so_3188160_ff_12687 | so_3188160_ff_12687 | 6_report | 0.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3188160_tt_12687 | so_3188160_tt_12687 | 6_report | 0.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 4.7 | last meaningful line 0.0 h ago (1198/1198 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_21 | codex2-headdie-route-t7_21 | drt | 0.2 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_25 | codex2-headdie-route-t7_25 | drt | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_4 | codex2-headdie-route-t7_4 | drt | 0.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | pregrt_ff_hold | 3.1 | repair_TNS best 51155.4 last 51155.4 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 11.0 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 7.8 | last meaningful line 0.7 h ago (277/278 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 8.1 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-2520887 | cbn_q00 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_TT | 8.5 | last meaningful line 0.0 h ago (3002/3002 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 11.3 | repair_Viol best 1612 last 1612 rows 79 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | pregrt_ff_hold | 11.2 | repair_TNS best 104649 last 104649 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 6.9 | last meaningful line 0.0 h ago (1851/1851 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | merged_gds_drc | 3.9 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 5_2_route | 3.8 | drt_violations best 6351 last 6351 rows 2 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 3.8 | drt_violations best 909 last 909 rows 4 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_2_route | 3.8 | drt_violations best 126 last 126 rows 6 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.377 last 0.377 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2849124 | ot_s81sl_leaf__t11 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7559 last 0.7559 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2203488 | ot_s81sl_leaf__t17 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8626 last 0.8871 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1934946 | ot_s81sl_leaf__t25 | 3_3_place_gp | 0.6 | last meaningful line 0.2 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t35-2422157 | ot_s81sl_leaf__t35 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7301 last 0.7588 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-2379030 | ot_s81sl_leaf__t51 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8244 last 0.8244 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 4.2 | last meaningful line 1.3 h ago (67/67 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 4.2 | last meaningful line 1.3 h ago (80/80 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 7.9 | last meaningful line 0.2 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 8.6 | repair_Remaining best 223976 last 223976 rows 260 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | pregrt_ff_hold | 7.1 | repair_TNS best 63767.6 last 63767.6 rows 379 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_FF | 8.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 8.1 | last meaningful line 0.7 h ago (282/283 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 8.1 | last meaningful line 0.7 h ago (158/158 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 8.1 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 10.9 | drt_violations best 10 last 10 rows 17 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 6.7 | last meaningful line 0.6 h ago (156/156 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kvcore-qkd_ectlk_q3__216x172.8_-2825622 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.3 | overflow best 0.561 last 0.5721 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 0.9 | last meaningful line 0.8 h ago (90/90 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1249244-15713 | 1249244 | fresh | 0.8 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1367898-26001 | 1367898 | drt | 0.8 | last meaningful line 0.1 h ago (287/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 2.9 | last meaningful line 2.8 h ago (90/90 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-1710627-28583 | 1710627 | drt | 0.7 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1801156-14360 | 1801156 | drt | 0.6 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1881688-6375 | 1881688 | drt | 0.6 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1970431-11845 | 1970431 | drt | 0.6 | last meaningful line 0.1 h ago (234/234 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2037251-14410 | 2037251 | drt | 0.5 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 0.5 | last meaningful line 0.1 h ago (207/207 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2102525-23440 | 2102525 | drt | 0.5 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2233990-14085 | 2233990 | drt | 0.5 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2282450-24768 | 2282450 | drt | 0.5 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2426110-31971 | 2426110 | drt | 0.4 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2426445-6976 | 2426445 | drt | 0.4 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2630017-21813 | 2630017 | drt | 0.3 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2631721-15451 | 2631721 | drt | 0.3 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2633765-9275 | 2633765 | drt | 0.3 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2636793-27083 | 2636793 | drt | 0.3 | last meaningful line 0.1 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2639305-8084 | 2639305 | drt | 0.3 | last meaningful line 0.1 h ago (210/210 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2639764-29405 | 2639764 | drt | 0.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2640067-28280 | 2640067 | drt | 0.3 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2642772-14946 | 2642772 | drt | 0.3 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2643412-13513 | 2643412 | drt | 0.3 | last meaningful line 0.1 h ago (224/224 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2645023-8095 | 2645023 | drt | 0.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2647455-28875 | 2647455 | drt | 0.3 | last meaningful line 0.1 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2649251-21411 | 2649251 | drt | 0.3 | last meaningful line 0.1 h ago (215/215 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2650499-12892 | 2650499 | drt | 0.3 | last meaningful line 0.1 h ago (224/224 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2652141-11703 | 2652141 | drt | 0.3 | last meaningful line 0.1 h ago (214/214 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2652771-6424 | 2652771 | drt | 0.3 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2653670-6963 | 2653670 | drt | 0.3 | last meaningful line 0.1 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2655211-27655 | 2655211 | drt | 0.3 | last meaningful line 0.1 h ago (219/219 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2655814-11289 | 2655814 | drt | 0.3 | last meaningful line 0.1 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2656677-18205 | 2656677 | drt | 0.3 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2657257-18207 | 2657257 | drt | 0.3 | last meaningful line 0.1 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2901296-31862 | 2901296 | drt | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2925641-26054 | 2925641 | drt | 0.2 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3023354-32048 | 3023354 | drt | 0.2 | last meaningful line 0.1 h ago (219/219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3079995-9074 | 3079995 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3150488-22105 | 3150488 | drt | 0.2 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3203811-2249 | 3203811 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3372710-7268 | 3372710 | drt | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3375023-17585 | 3375023 | drt | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3377452-20579 | 3377452 | drt | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3377689-26161 | 3377689 | drt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3378900-29161 | 3378900 | drt | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3380808-23721 | 3380808 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3380905-7018 | 3380905 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3381288-6402 | 3381288 | drt | 0.1 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3381545-15979 | 3381545 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3382186-22608 | 3382186 | drt | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 1.4 | last meaningful line 0.1 h ago (524/524 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 1.4 | last meaningful line 0.0 h ago (752/752 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 1.3 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 1.3 | last meaningful line 0.1 h ago (626/626 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | so_3547997_short_649604ee90 | so_3547997_short_649604ee90 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1360140 | codex3-drt-ubuntu | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5102/5102 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | codex3-drt-ubuntu-1361277 | codex3-drt-ubuntu | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4963/4963 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-1324379 | cbf_q01_s2 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-931774 | cbn_q00 | 5_1_grt | 0.5 | last meaningful line 0.2 h ago (157/157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7115/7115 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 14.7 | last meaningful line 1.2 h ago (291/292 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | abstract_exact | 13.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wo-1019212 | kv3_hub_Wo | 2_1_floorplan | 0.5 | last meaningful line 0.2 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3821403 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 1.4 | overflow best 0.3042 last 0.4182 rows 86 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2893511 | ot_s81sl_leaf__t10 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6712/6712 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-1279418 | ot_s81sl_leaf__t21 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7715 last 0.8109 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-1439538 | ot_s81sl_leaf__t27 | 3_1_place_gp_skip_io | 0.2 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-1307781 | ot_s81sl_leaf__t39 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1208/1208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-1427231 | ot_s81sl_leaf__t44 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (1963/1963 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.4 | overflow best 0.316 last 0.316 rows 60 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1500673 | ot_s81sl_leaf__t53 | 2_3_floorplan_tapcell | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2893366 | ot_s81sl_leaf__t53 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6555/6555 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t59-1619238 | ot_s81sl_leaf__t59 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 14.3 | last meaningful line 1.0 h ago (288/289 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 10.7 | repair_TNS best 170812 last 170812 rows 1625 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 19.5 | grt_hold_TNS best 1.27946e+06 last 1.27946e+06 rows 12 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 12.0 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 1.7 | last meaningful line 0.1 h ago (297/297 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-1291468-21556 | 1291468 | drt | 0.3 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1298251-4269 | 1298251 | drt | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1738301-14918 | 1738301 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1801569-6136 | 1801569 | drt | 0.0 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 4.9 | last meaningful line 1.0 h ago (296/297 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (1156/1156 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 2.1 | last meaningful line 0.0 h ago (2342/2342 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_1 | 2.0 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_1 | 2.0 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 1.9 | last meaningful line 1.5 h ago (202/208 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 1.3 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_1325255_ff_88139 | so_1325255_ff_88139 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | so_1325255_tt_88139 | so_1325255_tt_88139 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc8 | tiles_htree_legal_coarse_tiles_plan | tiles_htree_legal_coarse_tiles_plan | plan | 1.4 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | codex3-place-ubuntu-1009775 | codex3-place-ubuntu | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | pregrt_ff_hold | 6.1 | repair_TNS best 1360.69 last 1360.69 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 6.1 | last meaningful line 4.5 h ago (56/69 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | hat_gate_before_FF | 2.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 2.0 | last meaningful line 1.0 h ago (317/1324 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.1 | overflow best 0.3012 last 0.5909 rows 56 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-1469232 | ot_s81sl_leaf__t68 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.5087 last 0.5087 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 17.9 | drt_violations best 151001 last 151001 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 1.7 | last meaningful line 0.3 h ago (317/317 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 1.8 | last meaningful line 0.5 h ago (305/306 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 12.7 | last meaningful line 0.2 h ago (3096/3111 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| epyc9 | drdfull_regionwide_legal_route_ck | drdfull_regionwide_legal_route_ck | combo | 0.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1131090-5335 | 1131090 | setup-witness.client | 0.6 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1408941-17127 | 1408941 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1547956-17695 | 1547956 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1548040-17385 | 1548040 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1579029-32497 | 1579029 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (296/297 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 2.9 | last meaningful line 2.5 h ago (245/246 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 2.6 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3578572-19325 | 3578572 | chain-launch | 2.1 | last meaningful line 0.5 h ago (474/474 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | deck_pin | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_1 | 2.0 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 1.6 | drt_violations best 47006 last 47006 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 4.0 | drt_violations best 195033 last 195033 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | tiles_regionwide_tiles_plan | tiles_regionwide_tiles_plan | plan | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q00__cldbcda913-2696308 | cbn_q00 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (311/311 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | hat_gate_before_FF | 3.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1324/1860 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (9258/9258 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 16.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2364804-25847 | 2364804 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-2391170-15294 | 2391170 | gen_lint_yosys | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 1.4 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3615648-28980 | 3615648 | drt | 1.4 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 1.4 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3625414-24822 | 3625414 | drt | 1.4 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3631034-30684 | 3631034 | drt | 1.4 | last meaningful line 0.0 h ago (800/800 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3639392-7173 | 3639392 | drt | 1.4 | last meaningful line 0.0 h ago (409/409 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 1.4 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 1.4 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3654564-29720 | 3654564 | drt | 1.4 | last meaningful line 0.0 h ago (680/680 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3658711-27836 | 3658711 | drt | 1.4 | last meaningful line 0.0 h ago (679/679 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 1.4 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 11.0 | last meaningful line 4.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 11.2 | last meaningful line 4.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 16.1 | last meaningful line 0.1 h ago (3053/3053 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 11.1 | drt_violations best 0 last 0 rows 4 | PROGRESS: drt_violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 27.2 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 11.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 170041 < best completed total 197382 (in-ite |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 5_2_route | 1.5 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 5_1_grt | 7.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 11.2 | last meaningful line 2.0 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | pregrt_ff_hold | 2.2 | repair_TNS best 0 last 0 rows 143 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 4_1_cts | 3.4 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 17.2 | repair_TNS best 507.725 last 507.725 rows 7 | before-window best 648.175, window best 507.725 | PROGRESS: repair_TNS improved 21.7 % in window |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 14.3 | drt_violations best 9303 last 9303 rows 2 | before-window best 54646, window best 9303 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 12.2 | drt_violations best 48246 last 48246 rows 1 | before-window best 48246, window best 48246 | PROGRESS: drt_violations: active iteration at 6097 < best completed total 48246 (in-iterat |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 12.1 | drt_violations best 35120 last 35120 rows 1 | before-window best 35120, window best 35120 | PROGRESS: drt_violations: active iteration at 5801 < best completed total 35120 (in-iterat |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 4_2_tapbal_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 12.1 | drt_violations best 12247 last 12247 rows 3 | before-window best 89124, window best 12247 | PROGRESS: drt_violations improved 86.3 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 18.7 | drt_violations best 7229 last 7229 rows 11 | before-window best 16402, window best 7229 | PROGRESS: drt_violations improved 55.9 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 23.1 | repair_Violations best 154962 last 154962 rows 137 | before-window best 237611, window best 154962 | PROGRESS: repair_Violations improved 34.8 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 19.7 | drt_violations best 1875 last 1875 rows 10 | before-window best 151586, window best 1875 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 11.1 | last meaningful line 4.5 h ago (38452/38452 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 17.4 | last meaningful line 0.3 h ago (2998/2998 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3263948-22752 | 3263948 | 4_1_cts | 2.4 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 17.7 | last meaningful line 0.3 h ago (619/619 lines) | PROGRESS: log still growing |  |

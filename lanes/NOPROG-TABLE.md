# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 11:54 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 223, 'NO-DATA': 16, 'PROGRESS': 23}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 9.8 | last meaningful line 8.3 h ago (56/439 lines) | NO-PROGRESS: no new non-iteration log line for 8.3 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.4 | grt rounds 6 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 -> 30:2707 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 18.0 | grt rounds 2 overflow 5:56617 -> 10:51395 | GRT-LABEL: DESIGN-FAIL: overflow 51395 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 3.3 | last meaningful line 0.0 h ago (1126/1126 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 3.8 | last meaningful line 0.0 h ago (1189/1189 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 2.9 | last meaningful line 0.0 h ago (901/901 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_8 | codex2-headdie-route-t28_8 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t29_12 | codex2-headdie-route-t29_12 | drt | 0.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 2.3 | last meaningful line 0.0 h ago (888/888 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_1 | codex2-headdie-route-t3_1 | drt | 1.5 | last meaningful line 0.0 h ago (882/882 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_19 | codex2-headdie-route-t3_19 | drt | 0.3 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_22 | codex2-headdie-route-t3_22 | drt | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_26 | codex2-headdie-route-t3_26 | drt | 0.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_3 | codex2-headdie-route-t3_3 | drt | 0.3 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_7 | codex2-headdie-route-t3_7 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 18.4 | last meaningful line 0.3 h ago (274/276 lines) | YOUNG: evidence 3.1 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 10.3 | last meaningful line 0.4 h ago (1940/1964 lines) | YOUNG: evidence 3.4 h < 6 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 9933.83 last 9933.83 rows 633 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 12527.4 last 12527.4 rows 700 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | postcts_gate_TT | 8.4 | last meaningful line -0.0 h ago (42741/42741 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 3.1 | overflow best 0.4392 last 0.4392 rows 33 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 11.2 | last meaningful line 0.5 h ago (270/271 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 11.5 | last meaningful line 0.8 h ago (270/271 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 11.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_2_route | 5.2 | last meaningful line 0.0 h ago (1041/1042 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (1217/1218 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 2.3 | last meaningful line 2.3 h ago (1/1 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 2.3 | last meaningful line 2.3 h ago (1/1 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-220714-26995 | 220714 | drt | 0.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2518128-3541 | 2518128 | pg_check | 1.6 | last meaningful line 0.9 h ago (10/10 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2518131-21947 | 2518131 | pg_check | 1.6 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-2779331-32028 | 2779331 | drt | 1.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3817865-27098 | 3817865 | native_import | 0.7 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3892639-19308 | 3892639 | drt | 0.7 | last meaningful line 0.1 h ago (204/204 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-4041648-15913 | 4041648 | drt | 0.5 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-4120828-17835 | 4120828 | drt | 0.5 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | postroute-watch | 3.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-67998-29109 | 67998 | - | 10.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-88716-16938 | 88716 | drt | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 2.8 | last meaningful line 0.5 h ago (281/281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 0.9 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 2.0 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | ap-render-otc-2541813-7293-2941106 | ap-render-otc-2541813-7293 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 5_2_route | 1.3 | drt_violations best 4702 last 4702 rows 2 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_transit-2886128 | hd_st_n3_transit | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 10.4 | repair_TNS best 2.4117e+06 last 2.4117e+06 rows 695 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | pregrt_ff_hold | 6.5 | last meaningful line 0.1 h ago (3267/3267 lines) | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 4.0 | last meaningful line 4.0 h ago (1/1 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1159358-9681 | 1159358 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 3.9 | last meaningful line 3.9 h ago (1/1 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 3.8 | last meaningful line 3.8 h ago (1/1 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 3.8 | last meaningful line 3.8 h ago (1/1 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | merged_1 | 1.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | merged_1 | 1.2 | last meaningful line 0.0 h ago (743/743 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | merged_1 | 1.2 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | run | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1625101-16933 | 1625101 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 11.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 3.7 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 3.6 | last meaningful line 3.6 h ago (1/1 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 3.6 | last meaningful line 3.6 h ago (1/1 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | otc-1907720-25639 | 1907720 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1998744-23083 | 1998744 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-2019534-9429 | 2019534 | deck_pin | 0.9 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2223595-31665 | 2223595 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2480448-5231 | 2480448 | stage1 | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2541813-7293 | 2541813 | 6_report | 0.5 | last meaningful line 0.3 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2698715-293 | 2698715 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 6_report | 10.5 | last meaningful line 0.3 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2826764-2748 | 2826764 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-2973206-29331 | 2973206 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2973389-32530 | 2973389 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3052274-7242 | 3052274 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | deck_pin | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 1.9 | last meaningful line 1.0 h ago (248/249 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | merged_2 | 1.8 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | merged_2 | 1.8 | last meaningful line 0.1 h ago (209/209 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | run | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 4.2 | last meaningful line 4.2 h ago (1/1 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 4.2 | last meaningful line 0.1 h ago (1133/1133 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_7 | codex2-headdie-route-t6_7 | drt | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_10 | codex2-headdie-route-t7_10 | drt | 0.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t7_14 | codex2-headdie-route-t7_14 | drt | 0.0 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | pregrt_ff_hold | 2.6 | repair_TNS best 66964 last 66964 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 10.5 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 7.3 | last meaningful line 0.5 h ago (275/276 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 7.6 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_TT | 8.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 10.8 | repair_TNS best 29896.6 last 29896.6 rows 594 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kit-1672749 | kit | tt_setup_repair | 10.7 | repair_Violations best 52579 last 52579 rows 34 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (1295/1821 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | abstract_exact | 3.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 5_2_route | 3.3 | drt_violations best 28427 last 28427 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 3.3 | drt_violations best 6519 last 6519 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_2_route | 3.3 | drt_violations best 5726 last 5726 rows 2 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 1323.3 last 1323.3 rows 939 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-1952235 | ot_s81sl_kv_leaf__t4 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl431c660f-1934946 | ot_s81sl_leaf__t25 | 2_4_floorplan_pdn | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2072865 | ot_s81sl_leaf__t40 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 3.7 | last meaningful line 0.8 h ago (67/67 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 3.7 | last meaningful line 0.8 h ago (80/80 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_1_grt | 7.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 8.1 | repair_Remaining best 393976 last 393976 rows 90 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | tt_setup_repair | 6.6 | repair_TNS best 7635.86 last 7635.86 rows 1771 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_TT | 8.1 | last meaningful line 0.2 h ago (2197/2197 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 7.6 | last meaningful line 0.3 h ago (157/157 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | hat_gate_before_TT | 7.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 10.4 | drt_violations best 70 last 70 rows 16 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (156/156 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | tt_setup_repair_grt | 7.2 | repair_Viol best 1164 last 1164 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 3_3_place_gp | 2.9 | overflow best 0.6584 last 0.6584 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | otc-1050971-27770 | 1050971 | drt | 0.4 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 0.4 | last meaningful line 0.3 h ago (90/90 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1249244-15713 | 1249244 | drt | 0.3 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1328841-10906 | 1328841 | drt | 0.3 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1367898-26001 | 1367898 | drt | 0.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 2.4 | last meaningful line 2.3 h ago (90/90 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-1710627-28583 | 1710627 | drt | 0.2 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1801156-14360 | 1801156 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1881688-6375 | 1881688 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1970431-11845 | 1970431 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2037251-14410 | 2037251 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2087455-2401 | 2087455 | drt | 0.0 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2102525-23440 | 2102525 | drt | 0.0 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 0.9 | last meaningful line 0.1 h ago (302/302 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 0.9 | last meaningful line 0.0 h ago (590/590 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 0.8 | last meaningful line 0.0 h ago (336/336 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 0.8 | last meaningful line 0.0 h ago (458/458 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | codex3-place-ubuntu-38828 | codex3-place-ubuntu | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | codex3-place-ubuntu-4036053 | codex3-place-ubuntu | 3_5_place_dp | 0.8 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6910/6911 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 14.2 | last meaningful line 0.8 h ago (291/292 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 11.6 | drt_violations best 35120 last 35120 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | abstract_exact | 14.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 6_report | 13.4 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3821403 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 0.9 | overflow best 0.8209 last 0.8209 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2893511 | ot_s81sl_leaf__t10 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9928 last 0.9928 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7503 last 0.7503 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_3_place_gp | 0.9 | overflow best 0.6399 last 0.6399 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2893366 | ot_s81sl_leaf__t53 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6405/6405 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 13.8 | last meaningful line 1.3 h ago (286/287 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 10.2 | repair_TNS best 383053 last 383053 rows 1050 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 19.0 | grt_hold_TNS best 1.30002e+06 last 1.30002e+06 rows 10 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 11.5 | last meaningful line 0.2 h ago (149/149 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 1.2 | last meaningful line 0.3 h ago (166/166 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 4.4 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_2_route | 1.6 | last meaningful line -0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 1.6 | last meaningful line -0.0 h ago (1813/1813 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-278083-31413 | 278083 | drt | 0.5 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_1 | 1.5 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_1 | 1.5 |  | NO-DATA: empty log |  |
| epyc8 | otc-2839240-9644 | 2839240 | route | 1.5 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 1.4 | last meaningful line 1.0 h ago (202/207 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3911382-18973 | 3911382 | drt | 0.8 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 0.8 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3913882-31359 | 3913882 | drt | 0.8 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3914182-15890 | 3914182 | drt | 0.8 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3914691-16992 | 3914691 | drt | 0.8 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3914984-5245 | 3914984 | drt | 0.8 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3915947-3975 | 3915947 | drt | 0.8 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-3916207-8185 | 3916207 | fresh | 0.8 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3917130-28836 | 3917130 | drt | 0.8 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-586368-20002 | 586368 | drt | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-701850-23645 | 701850 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-905266-25323 | 905266 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_htree_legal_coarse_tiles_plan | tiles_htree_legal_coarse_tiles_plan | plan | 0.9 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | codex3-place-ubuntu-1009775 | codex3-place-ubuntu | 3_3_place_gp | 0.3 | overflow best 0.5183 last 0.5251 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 5.6 | last meaningful line 4.0 h ago (56/68 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (1321/1815 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 1.5 | last meaningful line 0.5 h ago (317/1322 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (539/539 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1088938 | ot_s81sl_leaf__t74 | tt_setup_measure_grt | 0.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 17.4 | drt_violations best 151001 last 151001 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 1.2 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_2_route | 6.8 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 1.3 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 12.2 | last meaningful line 0.2 h ago (3002/3002 lines) | YOUNG: evidence 2.0 h < 6 h |  |
| epyc9 | drdfull_regionwide_route_ck | drdfull_regionwide_route_ck | combo | 0.0 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1102904-27388 | 1102904 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1131090-5335 | 1131090 | short.client | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1204366-25265 | 1204366 | short.client | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1205299-2599 | 1205299 | short.client | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1242509-21041 | 1242509 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1249394-5241 | 1249394 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1251373-7350 | 1251373 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 2.9 | last meaningful line 0.7 h ago (292/293 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 2.4 | last meaningful line 2.0 h ago (244/244 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 2.1 | last meaningful line 0.2 h ago (220/220 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3578572-19325 | 3578572 | chain-launch | 1.6 | last meaningful line 0.0 h ago (474/474 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | deck_pin | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_1 | 1.5 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (250/251 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 3.5 | last meaningful line 0.5 h ago (304/305 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | so_3584067_pg_35567 | so_3584067_pg_35567 | tt_setup_measure_grt | 1.3 | last meaningful line 0.1 h ago (24/24 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q00__cldbcda913-2696308 | cbn_q00 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 1.1 | last meaningful line 0.7 h ago (175/175 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (9231/9231 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 16.3 |  | NO-DATA: no log found |  |
| intel2 | otc-2364804-25847 | 2364804 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-2391170-15294 | 2391170 | gen_lint_yosys | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-3577737-21312 | 3577737 | drt | 1.1 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3581127-3853 | 3581127 | drt | 1.1 | last meaningful line 0.0 h ago (702/702 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3583037-4242 | 3583037 | drt | 1.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3593194-29 | 3593194 | drt | 1.1 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3594473-8024 | 3594473 | fresh | 1.1 | last meaningful line -0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3601531-23999 | 3601531 | drt | 1.1 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3603987-28951 | 3603987 | drt | 1.1 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3605792-28436 | 3605792 | fresh | 1.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3607892-2456 | 3607892 | drt | 1.1 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3610742-4080 | 3610742 | fresh | 1.1 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 1.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3615648-28980 | 3615648 | drt | 1.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 1.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3622098-18053 | 3622098 | drt | 1.1 | last meaningful line 0.0 h ago (690/690 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3625414-24822 | 3625414 | drt | 1.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3627455-2115 | 3627455 | drt | 1.0 | last meaningful line 0.1 h ago (289/289 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3631034-30684 | 3631034 | drt | 1.0 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3636829-19724 | 3636829 | drt | 1.0 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3639392-7173 | 3639392 | drt | 1.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3642000-13102 | 3642000 | drt | 1.0 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 1.0 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 1.0 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3654564-29720 | 3654564 | drt | 1.0 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3658711-27836 | 3658711 | drt | 1.0 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 1.0 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 10.5 | last meaningful line 3.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 10.7 | last meaningful line 3.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 15.6 | last meaningful line 0.5 h ago (3039/3039 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 10.6 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 1 < best completed total 96 (in-iteration DR |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 26.7 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 10.7 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 170041 < best completed total 197382 (in-ite |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_2_route | 7.3 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 10.9 | last meaningful line 1.8 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 16.7 | last meaningful line 0.2 h ago (2927/2927 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 13.8 | drt_violations best 9303 last 9303 rows 2 | before-window best 54646, window best 9303 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 11.7 | drt_violations best 48246 last 48246 rows 1 | before-window best 48246, window best 48246 | PROGRESS: drt_violations: active iteration at 10349 < best completed total 48246 (in-itera |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 11.6 | drt_violations best 16967 last 16967 rows 2 | before-window best 89124, window best 16967 | PROGRESS: drt_violations improved 81.0 % in window |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 18.2 | drt_violations best 7229 last 7229 rows 11 | before-window best 38496, window best 7229 | PROGRESS: drt_violations improved 81.2 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 22.6 | repair_Violations best 156696 last 156875 rows 94 | before-window best 237611, window best 156696 | PROGRESS: repair_Violations improved 34.1 % in window |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_2_tapbal_grt | 5.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 19.2 | drt_violations best 2252 last 2252 rows 7 | before-window best 151586, window best 2252 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 10.6 | last meaningful line 4.0 h ago (38452/38452 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 16.9 | repair_TNS best 1340 last 1340 rows 7 | before-window best 1568.2, window best 1340 | PROGRESS: repair_TNS improved 14.6 % in window |  |
| epyc9 | otc-3263948-22752 | 3263948 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 17.2 | last meaningful line 0.2 h ago (574/574 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | tt_setup_repair_grt | 3.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

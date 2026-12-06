# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 11:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 3, 'YOUNG': 239, 'NO-DATA': 18, 'PROGRESS': 16}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 9.6 | last meaningful line 8.0 h ago (56/71 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.2 | grt rounds 5 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 17.7 | grt rounds 2 overflow 5:56617 -> 10:51395 | GRT-LABEL: DESIGN-FAIL: overflow 51395 at round 10 > 1000 |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_1_grt | 1.3 | grt rounds 1 overflow 2:30667 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 3.0 | last meaningful line 0.0 h ago (1071/1071 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 3.5 | last meaningful line 0.0 h ago (1181/1181 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 2.7 | last meaningful line 0.1 h ago (893/893 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_15 | codex2-headdie-route-t28_15 | drt | 0.5 | last meaningful line 0.0 h ago (867/867 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_22 | codex2-headdie-route-t28_22 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 2.1 | last meaningful line 0.1 h ago (791/791 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_1 | codex2-headdie-route-t3_1 | drt | 1.3 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_11 | codex2-headdie-route-t3_11 | drt | 0.3 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_15 | codex2-headdie-route-t3_15 | drt | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_19 | codex2-headdie-route-t3_19 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_24 | codex2-headdie-route-t3_24 | drt | 0.2 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_3 | codex2-headdie-route-t3_3 | drt | 0.1 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 18.2 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 10.0 | last meaningful line 0.1 h ago (1940/1946 lines) | YOUNG: evidence 3.1 h < 6 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 9933.83 last 9933.83 rows 385 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | pregrt_ff_hold | 2.3 | repair_TNS best 12527.4 last 12527.4 rows 398 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | postcts_gate_TT | 8.1 | last meaningful line -0.0 h ago (934/934 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.8 | overflow best 0.5885 last 0.5885 rows 14 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (270/271 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 11.3 | last meaningful line 0.5 h ago (270/271 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 15.4 | last meaningful line 0.3 h ago (3039/3039 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 11.1 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_2_route | 5.0 | last meaningful line -0.0 h ago (928/928 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 2.4 | last meaningful line 1.2 h ago (1167/1167 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2518128-3541 | 2518128 | pg_check | 1.4 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2518131-21947 | 2518131 | pg_check | 1.4 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-2779331-32028 | 2779331 | drt | 1.2 | last meaningful line 0.2 h ago (206/206 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2780251-17984 | 2780251 | drt | 1.2 | last meaningful line 0.0 h ago (453/453 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 7.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3817865-27098 | 3817865 | native_import | 0.5 | last meaningful line 0.1 h ago (120/120 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3892639-19308 | 3892639 | drt | 0.4 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-4041648-15913 | 4041648 | drt | 0.3 | last meaningful line 0.1 h ago (194/194 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-4120828-17835 | 4120828 | drt | 0.2 | last meaningful line 0.1 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | route | 2.8 | last meaningful line 1.2 h ago (130/130 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 10.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-88716-16938 | 88716 | drt | 0.1 | last meaningful line 0.1 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 2.5 | last meaningful line 0.3 h ago (281/281 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 0.7 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 1.8 | last meaningful line 1.6 h ago (10/10 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-slw-fe-v2--cle312294d-dump-2479033 | slw-fe-v2--cle312294d-dump | postplace_setup | 0.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_2_route | 6.8 | drt_violations best 48246 last 48246 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1472747 | cbx_q10 | 5_2_route | 0.8 | drt_violations best 35120 last 35120 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 9.9 | repair_TNS best 2.56703e+06 last 2.56703e+06 rows 542 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | hat_gate_before_TT | 6.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | pregrt_ff_hold | 6.0 | repair_TNS best 18279 last 18279 rows 1620 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | eco2-base-2179235 | eco2-base | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 3.5 | last meaningful line 3.5 h ago (1/1 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 3.5 | last meaningful line 3.5 h ago (1/1 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | otc-1159358-9681 | 1159358 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 3.4 | last meaningful line 3.4 h ago (1/1 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 3.4 | last meaningful line 3.4 h ago (1/1 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 3.4 | last meaningful line 3.4 h ago (1/1 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 3.4 | last meaningful line 3.4 h ago (1/1 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 3.3 | last meaningful line 3.3 h ago (1/1 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 3.3 | last meaningful line 3.3 h ago (1/1 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | otc-1615977-23049 | 1615977 | merged_0 | 0.7 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1616121-2384 | 1616121 | merged_1 | 0.7 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1616199-14960 | 1616199 | merged_1 | 0.7 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1618243-19596 | 1618243 | run | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1625101-16933 | 1625101 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 10.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 3.2 | last meaningful line 3.2 h ago (1/1 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-1727448-29081 | 1727448 | shorts | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 3.1 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 3.1 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-1907720-25639 | 1907720 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1998744-23083 | 1998744 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2019534-9429 | 2019534 | deck_pin | 0.4 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2223595-31665 | 2223595 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2266083-6549 | 2266083 | witness | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2330582-17800 | 2330582 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2332186-6238 | 2332186 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2480418-2229 | 2480418 | 5_3_fillcell | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2480448-5231 | 2480448 | stage1 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2480868-4718 | 2480868 | gen_lint_yosys | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_3_fillcell | 10.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | merged_2 | 1.4 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 1.4 | last meaningful line 1.0 h ago (246/247 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | merged_2 | 1.3 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | merged_2 | 1.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | merged_1 | 1.3 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 3.7 | last meaningful line 3.7 h ago (1/1 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 3.6 | last meaningful line 0.7 h ago (270/271 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 3.9 | last meaningful line 0.0 h ago (1129/1129 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_3 | codex2-headdie-route-t4_3 | drt | 2.7 | last meaningful line 0.1 h ago (1137/1137 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_2 | codex2-headdie-route-t6_2 | drt | 1.3 | last meaningful line 0.0 h ago (1243/1243 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_3 | codex2-headdie-route-t6_3 | drt | 1.0 | last meaningful line 0.0 h ago (1004/1004 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | pregrt_ff_hold | 2.4 | repair_TNS best 66964 last 66964 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 10.2 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 7.1 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 7.4 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | postcts_gate_TT | 7.8 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 10.5 | repair_TNS best 173579 last 173579 rows 97 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kit-1672749 | kit | tt_setup_repair | 10.5 | repair_Violations best 56814 last 56814 rows 30 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | 5_2_route | 3.2 | drt_violations best 1396 last 1396 rows 3 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 5_2_route | 3.1 | drt_violations best 28427 last 28427 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 3.1 | drt_violations best 28012 last 28012 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_2_route | 3.1 | drt_violations best 27256 last 27256 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | pregrt_ff_hold | 1.5 | repair_TNS best 1323.3 last 1323.3 rows 532 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-3390403 | ot_s81_spine_h9r2__t1 | 5_1_grt | 1.5 | repair_Remaining best 56939 last 56939 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 3.4 | last meaningful line 0.5 h ago (67/67 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 3.4 | last meaningful line 0.5 h ago (80/80 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (266/268 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | tt_setup_repair | 6.3 | repair_TNS best 11362.5 last 11362.5 rows 1109 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_TT | 7.8 | last meaningful line 0.1 h ago (2191/2191 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 7.4 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 7.4 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | tt_setup_repair_grt | 7.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 10.1 | drt_violations best 70 last 70 rows 14 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (2799/2849 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | 3_3_place_gp | 2.7 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1050971-27770 | 1050971 | drt | 0.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 0.2 | last meaningful line 0.1 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1249244-15713 | 1249244 | drt | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1328841-10906 | 1328841 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1367898-26001 | 1367898 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1426681-26404 | 1426681 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 2.2 | last meaningful line 2.0 h ago (90/90 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-3814156-7721 | 3814156 | gen_lint_yosys | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 0.6 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 0.6 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-558494-1958 | 558494 | drt | 0.6 | last meaningful line 0.0 h ago (479/479 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 0.6 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 0.6 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | codex3-place-ubuntu-38828 | codex3-place-ubuntu | 3_3_place_gp | 0.4 | overflow best 0.3169 last 0.3169 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | codex3-place-ubuntu-4036053 | codex3-place-ubuntu | 3_4_place_resized | 0.5 | repair_Remaining best 57922 last 57922 rows 46 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 14.0 | last meaningful line 0.5 h ago (291/292 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 11.4 | drt_violations best 48246 last 48246 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 11.4 | drt_violations best 35120 last 35120 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | generate_abstract | 14.4 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 4_1_cts | 1.5 | repair_Violations best 36 last 36 rows 2 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 6_report | 13.2 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3821403 | ot_s81sl_kv_leaf__t5 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.4368 last 0.4368 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2893511 | ot_s81sl_leaf__t10 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-473602 | ot_s81sl_leaf__t13 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9614 last 0.9614 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_2_place_iop | 0.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2893366 | ot_s81sl_leaf__t53 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 13.6 | last meaningful line 1.0 h ago (286/287 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 11.3 | drt_violations best 16967 last 16967 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 9.9 | repair_TNS best 503230 last 503230 rows 865 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 18.7 | grt_hold_TNS best 1.31573e+06 last 1.31573e+06 rows 10 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 11.3 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 1.0 | last meaningful line 0.5 h ago (165/165 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 4.1 | last meaningful line 1.3 h ago (294/295 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 1.3 | last meaningful line 0.0 h ago (1540/1540 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-278083-31413 | 278083 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_0 | 1.3 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_0 | 1.2 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2839240-9644 | 2839240 | route | 1.2 | last meaningful line 0.1 h ago (270/270 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (202/206 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3905488-10818 | 3905488 | drt | 0.6 | last meaningful line 0.1 h ago (206/206 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3911382-18973 | 3911382 | drt | 0.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3911630-26792 | 3911630 | drt | 0.6 | last meaningful line 0.0 h ago (572/572 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3912257-15590 | 3912257 | drt | 0.6 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 0.6 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3913600-11829 | 3913600 | drt | 0.6 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3913882-31359 | 3913882 | drt | 0.6 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3914137-3983 | 3914137 | drt | 0.6 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3914182-15890 | 3914182 | drt | 0.6 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3914691-16992 | 3914691 | drt | 0.6 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3914984-5245 | 3914984 | drt | 0.6 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3915605-4350 | 3915605 | drt | 0.6 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3915947-3975 | 3915947 | drt | 0.6 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3916207-8185 | 3916207 | drt | 0.6 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3916917-18954 | 3916917 | drt | 0.6 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3917130-28836 | 3917130 | drt | 0.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-3917196-5069 | 3917196 | drt | 0.6 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-394590-1890 | 394590 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-586368-20002 | 586368 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_htree_legal_coarse_tiles_plan | tiles_htree_legal_coarse_tiles_plan | plan | 0.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | codex3-place-ubuntu-1009775 | codex3-place-ubuntu | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 22.3 | repair_Violations best 158341 last 158341 rows 72 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_2_tapbal_grt | 5.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 5.4 | last meaningful line 3.8 h ago (56/67 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (270/1287 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (317/1321 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6462 last 0.6462 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 17.2 | drt_violations best 151001 last 151001 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 1.0 | last meaningful line 0.2 h ago (180/180 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | postcts_gate_FF | 6.5 | last meaningful line 0.2 h ago (38053/38053 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 1.0 | last meaningful line 0.2 h ago (166/166 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 11.9 | last meaningful line 0.7 h ago (1330/2991 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 2.6 | last meaningful line 0.5 h ago (292/293 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-2355701-7842 | 2355701 | route | 2.3 | last meaningful line 0.1 h ago (307/307 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 2.1 | last meaningful line 1.8 h ago (244/244 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 1.9 | last meaningful line 0.2 h ago (218/218 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3578572-19325 | 3578572 | 5_2_route | 1.4 | drt_violations best 4509 last 4509 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | deck_pin | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_0 | 1.2 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-902089-282 | 902089 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (246/247 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-952412-19741 | 952412 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-958662-9161 | 958662 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 3.2 | last meaningful line 0.7 h ago (302/303 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-977751-16081 | 977751 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1607264_short_b7bc11a3f7 | so_1607264_short_b7bc11a3f7 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3584067_pg_35567 | so_3584067_pg_35567 | signoff_20261206_190207_2150866 | 1.0 |  | NO-DATA: empty log |  |
| epyc9 | so_580089_ff_63678 | so_580089_ff_63678 | signoff_20261206_190207_2150866 | 0.5 |  | NO-DATA: empty log |  |
| epyc9 | so_580089_tt_63678 | so_580089_tt_63678 | signoff_20261206_190207_2150866 | 0.5 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbn_q00__cldbcda913-2696308 | cbn_q00 | 3_3_place_gp | 0.8 | overflow best 0.4331 last 0.4381 rows 23 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 0.6 | last meaningful line 0.3 h ago (174/174 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | hat_gate_before_FF | 2.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (1019/1036 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | hat_gate_before_FF | 2.3 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.3 h ago (9171/9171 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 15.9 |  | NO-DATA: no log found |  |
| intel2 | otc-2364804-25847 | 2364804 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2391170-15294 | 2391170 | gen_lint_yosys | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2504339-6043 | 2504339 | gen_lint_yosys | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-3576619-28203 | 3576619 | drt | 0.6 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3577737-21312 | 3577737 | drt | 0.6 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3581127-3853 | 3581127 | drt | 0.6 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3583037-4242 | 3583037 | drt | 0.6 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3584918-9604 | 3584918 | drt | 0.6 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3586645-19261 | 3586645 | drt | 0.6 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3588090-18759 | 3588090 | drt | 0.6 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3590466-9227 | 3590466 | drt | 0.6 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3593194-29 | 3593194 | drt | 0.6 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3594473-8024 | 3594473 | drt | 0.6 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3596853-30413 | 3596853 | drt | 0.6 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3599481-30633 | 3599481 | drt | 0.6 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3601531-23999 | 3601531 | drt | 0.6 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3603987-28951 | 3603987 | drt | 0.6 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3605792-28436 | 3605792 | drt | 0.6 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3607892-2456 | 3607892 | drt | 0.6 | last meaningful line 0.1 h ago (229/229 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3610742-4080 | 3610742 | drt | 0.6 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 0.6 | last meaningful line 0.1 h ago (207/207 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3615648-28980 | 3615648 | drt | 0.6 | last meaningful line 0.1 h ago (236/236 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 0.6 | last meaningful line 0.1 h ago (216/216 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3622098-18053 | 3622098 | drt | 0.6 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3623927-4086 | 3623927 | drt | 0.6 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3625414-24822 | 3625414 | drt | 0.6 | last meaningful line 0.2 h ago (244/244 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3627455-2115 | 3627455 | drt | 0.6 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3631034-30684 | 3631034 | drt | 0.6 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3633535-5743 | 3633535 | drt | 0.6 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3636829-19724 | 3636829 | drt | 0.6 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3639392-7173 | 3639392 | drt | 0.6 | last meaningful line 0.1 h ago (242/242 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3642000-13102 | 3642000 | drt | 0.6 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3645083-4583 | 3645083 | drt | 0.6 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 0.6 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 0.6 | last meaningful line 0.1 h ago (217/217 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3654564-29720 | 3654564 | drt | 0.6 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3658711-27836 | 3658711 | drt | 0.6 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 0.6 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-3664466-27843 | 3664466 | drt | 0.6 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 10.2 | last meaningful line 3.4 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 10.5 | last meaningful line 3.4 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 10.4 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 1 < best completed total 96 (in-iteration DR |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 26.5 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 10.4 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 170041 < best completed total 197382 (in-ite |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 10.4 | last meaningful line 1.3 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | pregrt_ff_hold | 7.1 | repair_TNS best 0 last 0 rows 131 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 16.4 | repair_TNS best 676.529 last 676.529 rows 12 | before-window best 985.748, window best 676.529 | PROGRESS: repair_TNS improved 31.4 % in window |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 13.6 | drt_violations best 9303 last 9303 rows 2 | before-window best 54646, window best 9303 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 18.0 | drt_violations best 7229 last 7229 rows 11 | before-window best 38496, window best 7229 | PROGRESS: drt_violations improved 81.2 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 18.9 | drt_violations best 3255 last 3255 rows 5 | before-window best 151586, window best 3255 | PROGRESS: drt_violations improved 97.9 % in window |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 10.4 | last meaningful line 3.7 h ago (38452/38452 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 16.6 | last meaningful line 0.1 h ago (2971/2971 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3263948-22752 | 3263948 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 17.0 | last meaningful line 0.4 h ago (572/572 lines) | PROGRESS: log still growing |  |

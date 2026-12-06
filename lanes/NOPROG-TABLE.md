# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 244, 'NO-DATA': 21, 'PROGRESS': 17}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 9.3 | last meaningful line 7.8 h ago (56/71 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-2876767 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 0.9 | grt rounds 4 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_1_grt | 1.1 | grt rounds 1 overflow 2:30667 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 2.8 | last meaningful line 0.1 h ago (861/861 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 3.3 | last meaningful line 0.1 h ago (1087/1087 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 2.4 | last meaningful line 0.1 h ago (794/794 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_15 | codex2-headdie-route-t28_15 | drt | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_19 | codex2-headdie-route-t28_19 | drt | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 1.9 | last meaningful line 0.0 h ago (781/781 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_22 | codex2-headdie-route-t2_22 | drt | 0.4 | last meaningful line -0.0 h ago (900/900 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_8 | codex2-headdie-route-t2_8 | drt | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_1 | codex2-headdie-route-t3_1 | drt | 1.0 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_11 | codex2-headdie-route-t3_11 | drt | 0.0 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_17 | codex2-headdie-route-t3_17 | drt | 0.3 | last meaningful line -0.0 h ago (756/756 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_20 | codex2-headdie-route-t3_20 | drt | 0.3 | last meaningful line 0.0 h ago (333/333 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 9.8 | last meaningful line 0.2 h ago (1884/1932 lines) | YOUNG: evidence 2.9 h < 6 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 16989.5 last 16989.5 rows 172 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 21643.2 last 21643.2 rows 158 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | postcts_gate_FF | 7.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.6 | overflow best 0.6461 last 0.6461 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 10.7 | last meaningful line 0.2 h ago (269/269 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 11.0 | last meaningful line 0.3 h ago (269/269 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 15.1 | last meaningful line 0.2 h ago (3039/3039 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 10.9 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-3880096 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_2_route | 0.2 | last meaningful line 0.0 h ago (1220/1220 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-3880221 | kvcore-qkd_ectlk_q3__216x172.8_ | 5_2_route | 0.2 | last meaningful line 0.0 h ago (26749/26750 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1091603-16611 | 1091603 | route | 2.1 | last meaningful line 2.0 h ago (232/232 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 2.1 | last meaningful line 1.0 h ago (1167/1167 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | macros_only_0 | 1.8 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | deck_pin | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-2518128-3541 | 2518128 | pg_check | 1.1 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2518131-21947 | 2518131 | pg_check | 1.1 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2779331-32028 | 2779331 | drt | 1.0 | last meaningful line 0.2 h ago (204/204 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2780251-17984 | 2780251 | drt | 1.0 | last meaningful line 0.1 h ago (262/262 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-2780258-15310 | 2780258 | drt | 1.0 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3817865-27098 | 3817865 | native_import | 0.2 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3850596-1609 | 3850596 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-3892639-19308 | 3892639 | drt | 0.2 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4041648-15913 | 4041648 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-558640-19644 | 558640 | route | 2.6 | last meaningful line 1.1 h ago (129/129 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 10.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 1.5 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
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
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 3.7 | last meaningful line 0.0 h ago (1033/1033 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_3 | codex2-headdie-route-t4_3 | drt | 2.5 | last meaningful line 0.0 h ago (1129/1129 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_2 | codex2-headdie-route-t6_2 | drt | 1.0 | last meaningful line 0.0 h ago (1083/1083 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_3 | codex2-headdie-route-t6_3 | drt | 0.8 | last meaningful line 0.0 h ago (735/735 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | tt_setup_repair | 2.1 | repair_Violations best 671 last 671 rows 14 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 10.0 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 6.8 | last meaningful line 0.2 h ago (274/274 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 7.1 | drt_violations best 39686 last 39686 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | hat_gate_after_TT | 7.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | tt_setup_repair | 10.3 | repair_Remaining best 304984 last 304984 rows 219 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kit-1672749 | kit | tt_setup_repair | 10.2 | repair_Viol best 1225 last 1225 rows 79 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (156/156 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | 5_2_route | 2.9 | drt_violations best 16704 last 16704 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 5_2_route | 2.8 | drt_violations best 28427 last 28427 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 2.8 | drt_violations best 28012 last 28012 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_2_route | 2.8 | drt_violations best 27256 last 27256 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | pregrt_ff_hold | 1.2 | repair_TNS best 67876.2 last 67876.2 rows 210 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-3390403 | ot_s81_spine_h9r2__t1 | pregrt_ff_hold | 1.3 | repair_TNS best 6810.16 last 6810.16 rows 788 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_5_place_dp | 3.2 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_5_place_dp | 3.2 | last meaningful line 0.3 h ago (80/80 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | pregrt_ff_hold | 6.9 | repair_TNS best 17550.4 last 17550.4 rows 1816 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 7.6 | last meaningful line 0.8 h ago (156/156 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | tt_setup_repair | 6.1 | repair_TNS best 27472.2 last 27472.2 rows 393 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | postcts_gate_TT | 7.6 | last meaningful line 0.2 h ago (1000/1000 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 7.1 | last meaningful line 0.5 h ago (278/279 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_1_grt | 7.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 7.1 | last meaningful line 0.3 h ago (1976/1993 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 9.9 | drt_violations best 73 last 73 rows 13 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | pregrt_ff_hold | 5.7 | last meaningful line 0.0 h ago (2084/2084 lines) | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 6.7 | last meaningful line 0.1 h ago (2799/2849 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | lec | 2.4 | LEC last write 0.1 h ago | YOUNG: evidence 2.4 h < 6 h |  |
| epyc7 | otc-122675-11961 | 122675 | chain3 | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | otc-123300-31765 | 123300 | chain3 | 0.7 |  | NO-DATA: empty log |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 1.9 | last meaningful line 1.8 h ago (90/90 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-3814156-7721 | 3814156 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-554292-25010 | 554292 | drt | 0.4 | last meaningful line 0.1 h ago (239/239 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-555015-16812 | 555015 | drt | 0.4 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-556366-13560 | 556366 | drt | 0.4 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-556519-12484 | 556519 | drt | 0.4 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-558494-1958 | 558494 | drt | 0.4 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-559271-21772 | 559271 | drt | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-559339-11614 | 559339 | drt | 0.3 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-559768-17851 | 559768 | drt | 0.3 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-559988-21574 | 559988 | drt | 0.3 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-560210-32542 | 560210 | drt | 0.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | codex3-place-ubuntu-38828 | codex3-place-ubuntu | 3_3_place_gp | 0.1 | overflow best 0.6067 last 0.6091 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | codex3-place-ubuntu-4036053 | codex3-place-ubuntu | 3_3_place_gp | 0.3 | overflow best 0.434 last 0.4991 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-98096 | cbn_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 13.7 | last meaningful line 0.7 h ago (289/290 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 11.2 | drt_violations best 48246 last 48246 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 11.1 | drt_violations best 35120 last 35120 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | generate_abstract | 14.1 | last meaningful line -0.0 h ago (15/15 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (1127/1127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 17.5 | last meaningful line 5.3 h ago (293/1303 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_3_fillcell | 12.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3821403 | ot_s81sl_kv_leaf__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9181 last 0.9181 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2893511 | ot_s81sl_leaf__t10 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3913519 | ot_s81sl_leaf__t3 | 2_2_floorplan_macro | 0.3 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3862590 | ot_s81sl_leaf__t5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7273 last 0.8381 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2893366 | ot_s81sl_leaf__t53 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 13.3 | last meaningful line 0.7 h ago (286/287 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 11.1 | drt_violations best 16967 last 16967 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 9.7 | repair_TNS best 636958 last 636958 rows 699 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 18.5 | grt_hold_TNS best 1.31573e+06 last 1.31573e+06 rows 9 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_2_route | 11.0 | last meaningful line -0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-3211497 | slw_su_c | 5_2_route | 0.7 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 3.9 | last meaningful line 1.0 h ago (294/295 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 1.1 | last meaningful line -0.0 h ago (1324/1324 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2808961-7771 | 2808961 | merged_0 | 1.0 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2813243-7834 | 2813243 | merged_0 | 1.0 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2839240-9644 | 2839240 | route | 1.0 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-3072513-3729 | 3072513 | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (202/205 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-3870810-17887 | 3870810 | drt | 0.4 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3905488-10818 | 3905488 | drt | 0.3 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3911382-18973 | 3911382 | drt | 0.3 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3911630-26792 | 3911630 | drt | 0.3 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3912257-15590 | 3912257 | drt | 0.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3913057-17400 | 3913057 | drt | 0.3 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3913599-12534 | 3913599 | drt | 0.3 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3913600-11829 | 3913600 | drt | 0.3 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3913882-31359 | 3913882 | drt | 0.3 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914137-3983 | 3914137 | drt | 0.3 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914182-15890 | 3914182 | drt | 0.3 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914222-21730 | 3914222 | drt | 0.3 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914348-23030 | 3914348 | drt | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914691-16992 | 3914691 | drt | 0.3 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3914984-5245 | 3914984 | drt | 0.3 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3915605-4350 | 3915605 | drt | 0.3 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3915947-3975 | 3915947 | drt | 0.3 | last meaningful line 0.1 h ago (224/224 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3916207-8185 | 3916207 | drt | 0.3 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3916917-18954 | 3916917 | drt | 0.3 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3917130-28836 | 3917130 | drt | 0.3 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3917196-5069 | 3917196 | drt | 0.3 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3917224-26753 | 3917224 | drt | 0.3 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-3981682-23577 | 3981682 | drt | 0.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-4077533-23558 | 4077533 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_htree_legal_coarse_tiles_plan | tiles_htree_legal_coarse_tiles_plan | plan | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 22.1 | repair_Violations best 161063 last 161173 rows 51 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_2_tapbal_grt | 5.1 | last meaningful line 0.2 h ago (56/59 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 5.1 | last meaningful line 3.5 h ago (56/66 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3824245 | kv3_hg_v1p2 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (317/319 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-703713 | ot_s81sl_leaf__t2 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3258268 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.4 | overflow best 0.307 last 0.5543 rows 55 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 16.9 | drt_violations best 151001 last 151001 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4099116 | sle_ctl | 5_2_route | 0.7 | last meaningful line 0.2 h ago (179/179 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | postcts_gate_FF | 6.3 | last meaningful line 0.1 h ago (38053/38053 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-4101659 | slw_su_c | 5_2_route | 0.8 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 11.7 | last meaningful line 0.4 h ago (1330/2967 lines) | YOUNG: evidence 1.5 h < 6 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2355701-7842 | 2355701 | route | 2.1 | last meaningful line 0.1 h ago (305/305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 1.9 | last meaningful line 1.5 h ago (244/244 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 1.6 | last meaningful line 0.2 h ago (216/216 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3442229-9631 | 3442229 | signoff_20261206_190207_2150866 | 1.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-3578572-19325 | 3578572 | 5_2_route | 1.1 | drt_violations best 4509 last 4509 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | macros_only_0 | 1.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-3801158-6832 | 3801158 | merged_0 | 1.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-626272-4642 | 626272 | drt | 0.2 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-626317-20926 | 626317 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-626502-21294 | 626502 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-626715-18790 | 626715 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-93242-20230 | 93242 | 5_2_route | 0.6 | last meaningful line 0.2 h ago (240/241 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 3.0 | last meaningful line 0.5 h ago (302/303 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | so_1607264_short_b7bc11a3f7 | so_1607264_short_b7bc11a3f7 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3584067_pg_35567 | so_3584067_pg_35567 | signoff_20261206_190207_2150866 | 0.8 |  | NO-DATA: empty log |  |
| epyc9 | so_580089_ff_63678 | so_580089_ff_63678 | signoff_20261206_190207_2150866 | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | so_580089_tt_63678 | so_580089_tt_63678 | signoff_20261206_190207_2150866 | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbn_q00__cldbcda913-2696308 | cbn_q00 | 3_3_place_gp | 0.5 | overflow best 0.4435 last 0.4437 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-3522893 | kv3_hg_v1p2 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (174/174 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | hat_gate_before_TT | 2.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1019/1019 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | tt_setup_repair_grt | 2.1 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (9171/9171 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 15.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2364804-25847 | 2364804 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2391170-15294 | 2391170 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2504339-6043 | 2504339 | gen_lint_yosys | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3576619-28203 | 3576619 | drt | 0.4 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3577737-21312 | 3577737 | drt | 0.4 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3581127-3853 | 3581127 | drt | 0.4 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3583037-4242 | 3583037 | drt | 0.4 | last meaningful line 0.1 h ago (225/225 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3584918-9604 | 3584918 | drt | 0.4 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3586645-19261 | 3586645 | drt | 0.4 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3588090-18759 | 3588090 | drt | 0.4 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3590466-9227 | 3590466 | drt | 0.4 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3593194-29 | 3593194 | drt | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3594473-8024 | 3594473 | drt | 0.4 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3596853-30413 | 3596853 | drt | 0.4 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3599481-30633 | 3599481 | drt | 0.4 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3601531-23999 | 3601531 | drt | 0.4 | last meaningful line 0.1 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3603987-28951 | 3603987 | drt | 0.4 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3605792-28436 | 3605792 | drt | 0.4 | last meaningful line 0.1 h ago (250/250 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3607892-2456 | 3607892 | drt | 0.4 | last meaningful line 0.1 h ago (223/223 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3610742-4080 | 3610742 | drt | 0.4 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3613151-5491 | 3613151 | drt | 0.4 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3615648-28980 | 3615648 | drt | 0.4 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3618092-30283 | 3618092 | drt | 0.4 | last meaningful line 0.1 h ago (210/210 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3622098-18053 | 3622098 | drt | 0.4 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3623927-4086 | 3623927 | drt | 0.4 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3625414-24822 | 3625414 | drt | 0.4 | last meaningful line 0.1 h ago (240/240 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3627455-2115 | 3627455 | drt | 0.4 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3631034-30684 | 3631034 | drt | 0.4 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3633535-5743 | 3633535 | drt | 0.4 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3636829-19724 | 3636829 | drt | 0.4 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3639392-7173 | 3639392 | drt | 0.4 | last meaningful line 0.1 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3642000-13102 | 3642000 | drt | 0.4 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3645083-4583 | 3645083 | drt | 0.4 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3648062-32611 | 3648062 | drt | 0.4 | last meaningful line 0.1 h ago (203/203 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3651662-3610 | 3651662 | drt | 0.4 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3654564-29720 | 3654564 | drt | 0.4 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3658711-27836 | 3658711 | drt | 0.4 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3660492-20572 | 3660492 | drt | 0.4 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3664466-27843 | 3664466 | drt | 0.4 | last meaningful line 0.1 h ago (249/249 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 17.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 10.0 | last meaningful line 3.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 10.2 | last meaningful line 3.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 4.7 | repair_TNS best 0 last 0 rows 81 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 10.1 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 21 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 26.2 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 10.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 188502 < best completed total 197382 (in-ite |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 10.4 | last meaningful line 1.3 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 16.2 | repair_TNS best 868.583 last 868.583 rows 5 | before-window best 985.748, window best 868.583 | PROGRESS: repair_TNS improved 11.9 % in window |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 13.3 | drt_violations best 9303 last 9303 rows 2 | before-window best 54646, window best 9303 | PROGRESS: drt_violations improved 83.0 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 17.7 | drt_violations best 9075 last 9075 rows 10 | before-window best 38496, window best 9075 | PROGRESS: drt_violations improved 76.4 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 18.7 | drt_violations best 5097 last 5097 rows 4 | before-window best 151586, window best 5097 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 10.1 | last meaningful line 3.5 h ago (38452/38452 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 16.4 | last meaningful line 0.1 h ago (2968/2968 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3263948-22752 | 3263948 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 16.7 | last meaningful line 0.2 h ago (572/572 lines) | PROGRESS: log still growing |  |

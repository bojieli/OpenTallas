# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 166, 'NO-DATA': 21, 'EXCLUDED': 1, 'PROGRESS': 22}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 15.2 | repair_TNS best 1400.38 last 1400.38 rows 1 | before-window best 1400.38, window best 1400.38 | NO-PROGRESS: repair_TNS best 1400.38 vs 1400.38 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX2-QCSUC decides; n |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 8.3 | last meaningful line 6.8 h ago (56/70 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (HEAD-HL8 decides; never |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:88240 -> 10:50132 | UNSIGNABLE: 5_1_grt.log latest setup WNS -678.43 ps (< -300, gate TT >= -42); job age 15.4 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc13 | otc-1457709-301 | 1457709 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:18745 -> 10:13867 | GRT-LABEL: DESIGN-FAIL: overflow 13867 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 6.6 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 1.8 | last meaningful line 0.0 h ago (738/738 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 2.3 | last meaningful line 0.0 h ago (810/810 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_1 | codex2-headdie-route-t26_1 | drt | 1.4 | last meaningful line 0.1 h ago (674/674 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 3.1 | last meaningful line 0.1 h ago (1065/1065 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_10 | codex2-headdie-route-t27_10 | drt | 0.4 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_14 | codex2-headdie-route-t27_14 | drt | 0.0 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_2 | codex2-headdie-route-t28_2 | drt | 0.5 | last meaningful line 0.0 h ago (857/857 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_9 | codex2-headdie-route-t28_9 | drt | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t29_13 | codex2-headdie-route-t29_13 | drt | 0.0 | last meaningful line -0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_1 | codex2-headdie-route-t2_1 | drt | 0.8 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t2_6 | codex2-headdie-route-t2_6 | drt | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t3_1 | codex2-headdie-route-t3_1 | drt | 0.0 | last meaningful line -0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 16.9 | last meaningful line 0.9 h ago (163/163 lines) | YOUNG: evidence 1.6 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 8.8 | last meaningful line 0.3 h ago (285/1293 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 6.9 | repair_Remaining best 313810 last 313810 rows 17 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.6 | last meaningful line 0.3 h ago (290/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | stage_odb_guard | 6.2 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_2_route | 9.7 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 10.0 | last meaningful line 0.2 h ago (148/148 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 14.1 | last meaningful line 2.5 h ago (1339/3004 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 9.9 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 3.4 | LEC last write 0.0 h ago | YOUNG: evidence 3.4 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 3.7 | last meaningful line 2.5 h ago (1936/2281 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (1573/1593 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-1091603-16611 | 1091603 | route | 1.1 | last meaningful line 1.0 h ago (231/231 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-1160248-27923 | 1160248 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1166/1166 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-1489013-18486 | 1489013 | deck_pin | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | macros_only_part_3.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | otc-2518128-3541 | 2518128 | pg_check | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2518129-8529 | 2518129 | extract_export | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2518131-21947 | 2518131 | extract_export | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2518150-8068 | 2518150 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 6.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-558640-19644 | 558640 | route | 1.6 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 9.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 1.3 | last meaningful line 0.8 h ago (155/155 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | tiles_htree_pinsep_tiles_plan | tiles_htree_pinsep_tiles_plan | plan | 0.5 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1487520 | cbn_q01 | postplace_setup | 2.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (278/279 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | tt_setup_repair | 8.6 | repair_TNS best 2.94806e+06 last 2.94806e+06 rows 172 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-kv3_hg_v3-1721042 | kv3_hg_v3 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l2__t1-1480787 | ot_s81_spine_h10r2l2__t1 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (604/635 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l3__t1-1482151 | ot_s81_spine_h10r2l3__t1 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (666/697 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (9717/9717 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v2__cle312294d-2665728 | slw_fe_v2 | 3_2_place_iop | 1.3 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-fin-460053 | eco2-fin | 5_3_fillcell | 0.2 | last meaningful line 0.2 h ago (32/32 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 6_report | 2.6 | last meaningful line 0.8 h ago (43/43 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 2.3 | last meaningful line 2.3 h ago (1/1 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 2.1 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 6_1_merge | 3.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 9.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-242452-28717 | 242452 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-296602-10536 | 296602 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3350000-9947 | 3350000 | gen_lint_yosys | 0.9 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3350469-21198 | 3350469 | gen_lint_yosys | 0.9 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3727792-29765 | 3727792 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3787869-14690 | 3787869 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3910813-809 | 3910813 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-40128-31133 | 40128 | 6_1_merge | 3.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4055075-6575 | 4055075 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4085108-1197 | 4085108 | gen_lint_yosys | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4141103-18053 | 4141103 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-528819-16405 | 528819 | merged_0 | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-545210-17591 | 545210 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-563224-25133 | 563224 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-593910-16825 | 593910 | parent | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-630740-3498 | 630740 | merged_0 | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-630741-16028 | 630741 | merged_0 | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-630742-11139 | 630742 | deck_pin | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-638750-32234 | 638750 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-738754-454 | 738754 | merged_3 | 2.5 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-770704-32656 | 770704 | merged_3 | 2.5 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-781917-29892 | 781917 | merged_3 | 2.5 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_2_route | 2.4 | last meaningful line 0.5 h ago (266/267 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 2.7 | last meaningful line 0.1 h ago (758/758 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_3 | codex2-headdie-route-t4_3 | drt | 1.5 | last meaningful line 0.0 h ago (748/748 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_16 | codex2-headdie-route-t6_16 | drt | 0.1 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t6_2 | codex2-headdie-route-t6_2 | drt | 0.0 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-849989 | bk_sel__t2 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7264/7264 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 9.0 | drt_violations best 99039 last 99039 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 5.8 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (283/285 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 6.1 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (271/284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (878/878 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | tt_setup_repair | 9.2 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (1242/1243 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | postcts_gate_FF | 1.8 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 5_2_route | 1.8 | last meaningful line 0.0 h ago (1236/1237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 5_2_route | 1.8 | last meaningful line 0.0 h ago (1227/1227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-3501168 | ot_s81_spine_h9r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.5042 last 0.5149 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-3390403 | ot_s81_spine_h9r2__t1 | 3_3_place_gp | 0.3 | overflow best 0.4513 last 0.4668 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 3_3_place_gp | 2.2 | overflow best 0.2004 last 0.2004 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 3_3_place_gp | 2.2 | overflow best 0.2045 last 0.2045 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | tt_setup_repair | 5.9 | repair_TNS best 15080.5 last 15080.5 rows 1431 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_1_grt | 6.6 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (6044/6044 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | hat_gate_after_TT | 6.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 5_1_grt | 6.5 | last meaningful line 1.0 h ago (300/1310 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | pregrt_ff_hold | 6.1 | repair_TNS best 24847.5 last 24847.5 rows 820 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_1_grt | 6.1 | last meaningful line 0.6 h ago (306/1864 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 8.9 | drt_violations best 1192 last 1192 rows 8 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | pregrt_ff_hold | 4.7 | repair_TNS best 48252.8 last 48252.8 rows 270 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvcore-li2_-4147537 | kvcore-li2_ | lec | 1.4 | LEC last write 0.1 h ago | YOUNG: evidence 1.4 h < 6 h |  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 0.9 | last meaningful line 0.8 h ago (90/90 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2772322-7685 | 2772322 | region | 0.5 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3814156-7721 | 3814156 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3138607_pg_95044 | so_3138607_pg_95044 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 12.7 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 12.3 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 10.2 | drt_violations best 48246 last 48246 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 10.1 | drt_violations best 35120 last 35120 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-2372962 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-2373518 | col_h9_r2__t1 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 16.5 | last meaningful line 4.2 h ago (293/1302 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 11.9 | drt_violations best 2643 last 2643 rows 3 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 12.3 | last meaningful line 0.5 h ago (282/283 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 10.1 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | tt_setup_repair | 8.7 | repair_TNS best 1.45208e+06 last 1.45208e+06 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 17.5 | grt_hold_TNS best 1.36934e+06 last 1.36934e+06 rows 6 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | postcts_gate_TT | 10.0 | last meaningful line -0.0 h ago (71815/71815 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_TT | 21.1 | last meaningful line 0.5 h ago (1892/1892 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 4.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-2497309-19997 | 2497309 | drt | 0.2 | last meaningful line 0.0 h ago (532/532 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2626665-4795 | 2626665 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2655305-12264 | 2655305 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2665376-14464 | 2665376 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (1143/1143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2696595-21504 | 2696595 | client | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | pregrt_ff_hold | 21.1 | repair_TNS best 68638 last 68638 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (1397/1397 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 4.1 | last meaningful line 2.5 h ago (56/64 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-2994428 | hd_lep0N_w | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (56/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-3598702 | kv3_hg_v1p2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (172/172 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3650724 | ot_s81sl_leaf__t11 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3258268 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9257 last 0.9257 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-3667261 | ot_s81sl_leaf__t69 | 2_3_floorplan_tapcell | 0.1 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | abstract_exact | 3.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 15.9 | drt_violations best 151001 last 151001 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | hat_gate_before_FF | 19.7 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 9.1 | last meaningful line 2.5 h ago (38452/38452 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | postcts_gate_TT | 5.3 | last meaningful line 0.2 h ago (38095/38095 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_2_route | 21.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 10.7 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-1886366-32194 | 1886366 | 5_2_route | 1.4 | last meaningful line 0.4 h ago (286/287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2329668-12336 | 2329668 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2355701-7842 | 2355701 | route | 1.1 | last meaningful line 0.2 h ago (291/291 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 0.9 | last meaningful line 0.5 h ago (244/244 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2603561-7036 | 2603561 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2706852-8160 | 2706852 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2870310-14494 | 2870310 | route | 0.6 | last meaningful line 0.1 h ago (210/210 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3035214-7963 | 3035214 | so8-launch | 0.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3177629-29827 | 3177629 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3177637-12386 | 3177637 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3263948-22752 | 3263948 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3442229-9631 | 3442229 | abstract_exact | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3578572-19325 | 3578572 | chain-launch | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | macros_only_part_2.clip | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (298/299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | so_1607264_pg_8219 | so_1607264_pg_8219 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | so_3584067_ff_35567 | so_3584067_ff_35567 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3584067_tt_35567 | so_3584067_tt_35567 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-1269927 | kv3_hub_Eo | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-1269062 | kv3_hub_Wo | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-1295298 | kv3_pc_v3 | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3852806 | sle_st_a_v2 | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (286/1291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-123294-28431 | 123294 | gen_lint_yosys | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 14.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2504339-6043 | 2504339 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2270802 | col_h9_r2__t1 | 3_3_place_gp | 0.2 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l2__t1-1170875 | ot_s81_spine_h10r2l2__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-ot_s81_spine_h10r2l3__t1-1170614 | ot_s81_spine_h10r2l3__t1 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 9.0 | last meaningful line 2.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 9.2 | last meaningful line 2.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | postplace_setup | 9.5 | last meaningful line 2.2 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 175 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 9.1 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 23 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 25.2 | drt_violations best 80375 last 80375 rows 3 | before-window best 119507, window best 80375 | PROGRESS: drt_violations improved 32.7 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 9.2 | drt_violations best 197382 last 197382 rows 1 | before-window best 197382, window best 197382 | PROGRESS: drt_violations: active iteration at 188502 < best completed total 197382 (in-ite |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 5_1_grt | 5.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-1107781-30690 | 1107781 | 5_1_grt | 2.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 9.2 | last meaningful line 0.2 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 9.2 | last meaningful line 0.2 h ago (791/791 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 8.7 | drt_violations best 53 last 72 rows 56 | before-window best 165962, window best 53 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 9.3 | last meaningful line 0.0 h ago (11444/11445 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native59-3329889 | native59 | pregrt_ff_hold | 4.9 | repair_TNS best 0 last 0 rows 208 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 13.1 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 16.7 | drt_violations best 10477 last 10477 rows 9 | before-window best 54692, window best 10477 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 17.7 | drt_violations best 38674 last 38674 rows 2 | before-window best 151586, window best 38674 | PROGRESS: drt_violations improved 74.5 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 15.4 | repair_TNS best 2223.84 last 2223.84 rows 12 | before-window best 2804.66, window best 2223.84 | PROGRESS: repair_TNS improved 20.7 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 15.7 | last meaningful line 0.4 h ago (566/566 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3847845 | sle_hc0 | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |

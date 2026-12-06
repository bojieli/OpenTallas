# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 163, 'NO-DATA': 34, 'PROGRESS': 25}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 2.2 | grt rounds 5 overflow 5:13259 -> 10:6420 -> 15:2357 -> 20:1488 -> 25:4204 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 5.1 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 14.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex2-headdie-route-t25_12 | codex2-headdie-route-t25_12 | drt | 0.3 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_2 | codex2-headdie-route-t25_2 | drt | 0.3 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_23 | codex2-headdie-route-t25_23 | drt | 0.1 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_27 | codex2-headdie-route-t25_27 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 0.8 | last meaningful line 0.0 h ago (532/532 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 1.6 | last meaningful line 0.1 h ago (685/685 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_4 | codex2-headdie-route-t26_4 | drt | 0.2 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_8 | codex2-headdie-route-t26_8 | drt | 0.1 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_11 | codex2-headdie-route-t27_11 | drt | 0.0 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_10 | codex2-headdie-route-t28_10 | drt | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_14 | codex2-headdie-route-t28_14 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t28_18 | codex2-headdie-route-t28_18 | drt | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 15.4 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 7.3 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (1969/1988 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-511385 | ot_s81sl_leaf__t7 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | stage_odb_guard | 4.7 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 7.5 | last meaningful line 0.7 h ago (43/43 lines) | YOUNG: evidence 7.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | postcts_gate_FF | 8.2 | last meaningful line 0.1 h ago (505/505 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | postcts_gate_FF | 8.5 | last meaningful line 0.0 h ago (953/953 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 12.6 | repair_Remaining best 284132 last 284132 rows 178 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 8.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.9 | LEC last write 0.0 h ago | YOUNG: evidence 1.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.9 | LEC last write 0.0 h ago | YOUNG: evidence 1.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 2.2 | repair_TNS best 9.682 last 9.682 rows 110 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.6 | repair_TNS best 28.101 last 28.101 rows 24 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (938/938 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-2606956 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.6 | overflow best 0.2982 last 0.332 rows 198 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1908802-823 | 1908802 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 1.9 | last meaningful line 0.1 h ago (190/190 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-558640-19644 | 558640 | route | 0.1 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-608771-1691 | 608771 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-67998-29109 | 67998 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1487520 | cbn_q01 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.0991 last 0.0991 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | postcts_gate_TT | 4.3 | last meaningful line -0.0 h ago (14555/14555 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | postcts_gate_FF | 4.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (8698/8698 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v3-1721042 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (562/562 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (9314/9314 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v2__cle312294d-2665728 | slw_fe_v2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.1 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 3.4 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 6_report | 1.3 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1107781-30690 | 1107781 | 5_1_grt | 1.0 | last meaningful line 0.7 h ago (328/1347 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1457709-301 | 1457709 | 5_1_grt | 0.8 | last meaningful line 0.3 h ago (1277/2282 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 5_3_fillcell | 2.0 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1691078-2837 | 1691078 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1724691-11372 | 1724691 | short_scan | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1766344-576 | 1766344 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1813009-8706 | 1813009 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1920431-29040 | 1920431 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2537684-22389 | 2537684 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 7.5 | drt_violations best 58 last 58 rows 35 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | otc-2787214-24918 | 2787214 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-40128-31133 | 40128 | 5_3_fillcell | 2.0 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-566091-27986 | 566091 | deck_pin | 1.4 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-566101-30783 | 566101 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-566362-17346 | 566362 | deck_pin | 1.4 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-574288-5116 | 574288 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-575514-10882 | 575514 | macros_only.clip | 1.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-738754-454 | 738754 | parent_only.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-744042-14243 | 744042 | macros_only.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-770241-17161 | 770241 | parent_only.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-770704-32656 | 770704 | merged.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-774264-12113 | 774264 | macros_only.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-781917-29892 | 781917 | merged.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-790890-6830 | 790890 | merged.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-802344-179 | 802344 | merged.clip | 1.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-905565-14062 | 905565 | deck_pin | 1.2 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-941157-16812 | 941157 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (249/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (230/236 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 1.2 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_17 | codex2-headdie-route-t4_17 | drt | 0.3 | last meaningful line -0.0 h ago (819/819 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_20 | codex2-headdie-route-t4_20 | drt | 0.3 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_24 | codex2-headdie-route-t4_24 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 7.5 | last meaningful line 0.4 h ago (281/282 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (1911/1937 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 3.4 | last meaningful line 0.2 h ago (1902/1956 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (271/271 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1892/1892 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (1942/1942 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 5.0 | last meaningful line 0.3 h ago (2159/2189 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 7.8 | last meaningful line 0.1 h ago (11368/11368 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 7.7 | last meaningful line 0.2 h ago (11177/11177 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2690301 | ot_s81_bftile__t1 | tt_setup_repair | 0.4 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994000 | ot_s81_bftile__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2994344 | ot_s81_bftile__t1 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t5-725968 | ot_s81_etile__t5 | 5_2_route | 1.0 | drt_violations best 650 last 650 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (6065/6065 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 5.1 | last meaningful line 0.2 h ago (6308/6308 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (5826/5826 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 5.1 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | postcts_gate_TT | 4.6 | last meaningful line 0.2 h ago (1107/1107 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (173/173 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (6298/6298 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 7.4 | drt_violations best 73112 last 73112 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (9384/9384 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | tt_setup_repair | 4.2 | repair_TNS best 0.771 last 0.771 rows 539 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | otc-292611-1548 | 292611 | gen_lint_yosys | 1.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-3677069-3107 | 3677069 | dumppins | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3729204-28521 | 3729204 | dumppins | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3729723-32321 | 3729723 | dumppins | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3730021-19297 | 3730021 | dumppins | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3730962-16244 | 3730962 | dumppins | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3731557-9673 | 3731557 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3733046-27740 | 3733046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3733945-7904 | 3733945 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1817240_pg_77059 | so_1817240_pg_77059 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2567929_pg_40794 | so_2567929_pg_40794 | signoff_bind | 1.0 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 11.2 | last meaningful line 0.1 h ago (278/278 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 10.8 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 8.7 | last meaningful line 0.5 h ago (288/289 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 8.6 | last meaningful line 0.7 h ago (280/281 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 11.6 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.0 | last meaningful line 2.8 h ago (293/1301 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 10.4 | drt_violations best 57936 last 57936 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-1465019 | kv3_hgi | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2646289 | ot_s81sl_leaf__t10 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_3_place_gp | 2.0 | overflow best 0.2998 last 0.5435 rows 398 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 10.8 | last meaningful line 0.5 h ago (275/275 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 5_1_grt | 7.2 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 8.6 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 16.0 | last meaningful line 0.1 h ago (910/910 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 8.5 | last meaningful line 0.0 h ago (983/983 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_TT | 19.6 | last meaningful line 0.1 h ago (879/879 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 1.4 | last meaningful line 0.5 h ago (283/283 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-3282090-7384 | 3282090 | combo | 0.2 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3713656-6237 | 3713656 | gen_lint_yosys | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | postplace_setup | 1.8 | last meaningful line 1.2 h ago (43/43 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 19.6 | repair_Violations best 46960 last 46960 rows 95 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (848/848 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 6.8 | last meaningful line 5.3 h ago (56/68 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 2.6 | last meaningful line 1.0 h ago (56/59 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-1587870 | hd_lep0N_w | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 4.6 | repair_TNS best 2.75869e+06 last 2.75869e+06 rows 354 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-1586766 | ot_s81sl_leaf__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 16.2 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | postcts_gate_TT | 2.0 | last meaningful line 0.1 h ago (52012/52012 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 14.4 | last meaningful line 0.5 h ago (302/303 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | hold_after_tt_grt | 3.6 | last meaningful line 0.1 h ago (2043/2043 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 7.6 | last meaningful line 1.0 h ago (38452/38452 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | postplace_setup | 2.3 | last meaningful line 1.0 h ago (43/43 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | stage_odb_guard | 2.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (2112/2129 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_FF | 19.7 | last meaningful line 0.2 h ago (829/829 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 9.2 | last meaningful line 0.5 h ago (3195/3257 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 5.4 | last meaningful line 0.2 h ago (257/257 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | otc-1579220-10173 | 1579220 | sta | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1579221-21054 | 1579221 | sta | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1582164-15820 | 1582164 | route | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1608568-24110 | 1608568 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1666456-14346 | 1666456 | gen_lint_check | 0.0 | last meaningful line -0.0 h ago (161/161 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1666497-11973 | 1666497 | gen_lint_check | 0.0 | last meaningful line -0.0 h ago (126/126 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2941118-5036 | 2941118 | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (1277/2283 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-2967560-13226 | 2967560 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3021021-27044 | 3021021 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (259/260 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-969967-6530 | 969967 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (281/281 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-970130-5128 | 970130 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_1491445_pg_52435 | so_1491445_pg_52435 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1607264_ff_8219 | so_1607264_ff_8219 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1607264_tt_8219 | so_1607264_tt_8219 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | svc-arrival-fable-bind23S | svc-arrival-fable-bind23S | test.v4.otrun | 0.9 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-2090839 | kv3_hg | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6123 last 0.6123 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-1872728 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1328 last 0.1328 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1469445 | kv3_hg_v1p6 | 3_3_place_gp | 0.7 | overflow best 0.4276 last 0.4276 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-1966451 | kv3_hgi_v1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-2187127 | kv3_hgi_v4 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-1860022 | kv3_hgi_v7 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6713 last 0.7234 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-1469701 | kv3_hgi_v8 | 3_3_place_gp | 0.7 | overflow best 0.2649 last 0.2649 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-1269927 | kv3_hub_Eo | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1541 last 0.1541 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-1545547 | kv3_hub_Wi | 2_1_floorplan | 0.7 | last meaningful line 0.2 h ago (1414/1414 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-1269062 | kv3_hub_Wo | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1548 last 0.1548 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v3-1295298 | kv3_pc_v3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8497 last 0.8701 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8e-1339981 | kv3_pv_v8e | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pve-1323527 | kv3_pve | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_sys_c-1233315 | kv3_sys_c | 3_4_place_resized | 0.9 | repair_Remaining best 163173 last 163173 rows 49 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2811885 | sle_hc2 | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2838165 | slw_fe_v1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 13.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2326053-5465 | 2326053 | sta | 0.3 | last meaningful line 0.1 h ago (1206/1206 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2326054-7829 | 2326054 | sta | 0.3 | last meaningful line 0.0 h ago (1205/1205 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | postcts_gate_FF | 8.5 | last meaningful line 0.5 h ago (16647/16647 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | postplace_setup | 7.7 | last meaningful line 0.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 7.7 | last meaningful line 0.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | postplace_setup | 8.0 | last meaningful line 0.7 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 2.2 | repair_TNS best 0 last 0 rows 104 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 2.2 | repair_TNS best 0 last 0 rows 43 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 7.6 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 40 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 23.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 7.7 | last meaningful line 1.3 h ago (301/302 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l2__t1-1480787 | ot_s81_spine_h10r2l2__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l3__t1-1482151 | ot_s81_spine_h10r2l3__t1 | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | tt_setup_repair | 4.3 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 7.9 | last meaningful line 1.5 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 7.9 | last meaningful line 1.5 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_repair | 3.4 | repair_TNS best 0 last 0 rows 207 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-ot_s81_bftile__t1-2992816 | ot_s81_bftile__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81_etile__t2-724611 | ot_s81_etile__t2 | 5_1_grt | 1.0 | grt_hold_TNS best 0 last 0 rows 3 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | pregrt_ff_hold | 4.6 | repair_TNS best 0 last 0 rows 102 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 13.7 | repair_TNS best 2381.17 last 2381.17 rows 5 | before-window best 2589.63, window best 2381.17 | PROGRESS: repair_TNS improved 8.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 70.9 | drt_violations best 85 last 85 rows 24 | before-window best 18221, window best 85 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 7.2 | last meaningful line 0.0 h ago (5503/5503 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 15.2 | drt_violations best 11182 last 11182 rows 8 | before-window best 182170, window best 11182 | PROGRESS: drt_violations improved 93.9 % in window |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | tt_setup_repair_grt | 18.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 13.9 | repair_TNS best 3672.55 last 3672.55 rows 11 | before-window best 4365.63, window best 3672.55 | PROGRESS: repair_TNS improved 15.9 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 14.2 | last meaningful line 0.4 h ago (558/558 lines) | PROGRESS: log still growing |  |

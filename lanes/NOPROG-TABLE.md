# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 8, 'YOUNG': 158, 'NO-DATA': 26, 'PROGRESS': 17}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.7 | grt rounds 3 overflow 5:13259 -> 10:6420 -> 15:2357 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 5_1_grt | 1.7 | grt rounds 3 overflow 5:13259 -> 10:6420 -> 15:2357 | GRT-LABEL: DESIGN-FAIL: overflow 6420 at round 10 > 1000 |  |
| epyc13 | otc-1107781-30690 | 1107781 | 5_1_grt | 0.3 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 4.6 | grt rounds 1 overflow 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 13.7 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 13.4 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 17.7 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 6.1 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 4.0 | last meaningful line 0.0 h ago (1402/1402 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_3 | codex2-headdie-route-t23_3 | drt | 1.5 | last meaningful line 0.0 h ago (1111/1111 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_2 | codex2-headdie-route-t24_2 | drt | 0.9 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_22 | codex2-headdie-route-t24_22 | drt | 0.3 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_5 | codex2-headdie-route-t24_5 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_3 | codex2-headdie-route-t25_3 | drt | 0.3 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_7 | codex2-headdie-route-t25_7 | drt | 0.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_10 | codex2-headdie-route-t26_10 | drt | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 1.1 | last meaningful line 0.0 h ago (671/671 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_27 | codex2-headdie-route-t26_27 | drt | 0.9 | last meaningful line 0.0 h ago (1006/1006 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_1 | codex2-headdie-route-t27_1 | drt | 0.7 | last meaningful line 0.0 h ago (1001/1001 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_17 | codex2-headdie-route-t27_17 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | hat_gate_before_TT | 14.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | hat_gate_before_FF | 6.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | postcts_gate_FF | 8.0 | last meaningful line 5.4 h ago (16647/16647 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | stage_odb_guard | 4.2 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | postplace_setup | 7.0 | last meaningful line 6.9 h ago (43/43 lines) | YOUNG: evidence 7.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | postplace_setup | 7.2 | last meaningful line 7.1 h ago (43/43 lines) | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | postplace_setup | 7.2 | last meaningful line 7.1 h ago (43/43 lines) | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | postcts_gate_TT | 7.7 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | postcts_gate_TT | 8.0 | last meaningful line -0.0 h ago (964/964 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 12.1 | repair_Remaining best 348132 last 348132 rows 114 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (985/994 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.4 | LEC last write 0.0 h ago | YOUNG: evidence 1.4 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 5_1_grt | 1.7 | last meaningful line -0.0 h ago (941/941 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 1.4 | LEC last write -0.0 h ago | YOUNG: evidence 1.4 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.7 | repair_TNS best 9.682 last 9.682 rows 56 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.1 | repair_Remaining best 9804 last 9804 rows 12 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.7 | overflow best 0.2977 last 0.5205 rows 226 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-2606956 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.1 | overflow best 0.3082 last 0.4996 rows 123 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1033447-29218 | 1033447 | - | 13.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-1908802-823 | 1908802 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 1.4 | last meaningful line 0.8 h ago (188/188 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-67998-29109 | 67998 | - | 7.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-1487520 | cbn_q01 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (1816/1855 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (1798/1831 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (8086/8086 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l2__t1-1480787 | ot_s81_spine_h10r2l2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2l3__t1-1482151 | ot_s81_spine_h10r2l3__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (6126/6126 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (9231/9231 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 2.7 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 5_3_fillcell | 0.6 | last meaningful line 0.5 h ago (44/44 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1114938-3856 | 1114938 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1140116-12630 | 1140116 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1196311-3699 | 1196311 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1240975-5283 | 1240975 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1280780-25197 | 1280780 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1301885-8533 | 1301885 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1314131-23380 | 1314131 | extract | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1361671-20166 | 1361671 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1408495-31853 | 1408495 | drt-resume | 0.1 | last meaningful line 0.0 h ago (1235/1235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1409103-9936 | 1409103 | drt-resume | 0.1 | last meaningful line 0.0 h ago (1235/1235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1457709-301 | 1457709 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1491239-28557 | 1491239 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1548984-25266 | 1548984 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 5_2_route | 1.2 | drt_violations best 1674 last 1674 rows 5 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 6.7 | drt_violations best 119 last 119 rows 15 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | otc-40128-31133 | 40128 | 5_2_route | 1.2 | drt_violations best 97 last 97 rows 10 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-504682-19051 | 504682 | route | 0.7 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-506249-15909 | 506249 | rebound-before.client | 0.7 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-536785-7718 | 536785 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-566091-27986 | 566091 | deck_pin | 0.6 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-566101-30783 | 566101 | deck_pin | 0.6 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-566362-17346 | 566362 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-574288-5116 | 574288 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-575514-10882 | 575514 | merged.clip | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-738754-454 | 738754 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-744042-14243 | 744042 | parent | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-770241-17161 | 770241 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-770704-32656 | 770704 | parent | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-774264-12113 | 774264 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-781917-29892 | 781917 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-790890-6830 | 790890 | parent | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-802344-179 | 802344 | parent | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-849537-6338 | 849537 | fresh | 0.5 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-905565-14062 | 905565 | parent | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-920706-2766 | 920706 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-941157-16812 | 941157 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-941912-30048 | 941912 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (211/211 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_272656_pg_62103 | so_272656_pg_62103 | pg_check | 0.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_2 | codex2-headdie-route-t2_2 | drt | 1.4 | last meaningful line 0.0 h ago (941/941 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 0.7 | last meaningful line 0.1 h ago (526/526 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_27 | codex2-headdie-route-t3_27 | drt | 0.5 | last meaningful line 0.0 h ago (793/793 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t4_13 | codex2-headdie-route-t4_13 | drt | 0.0 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-128105 | bk_sel__t2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 7.0 | last meaningful line 0.3 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (281/1290 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 2.9 | repair_Remaining best 141770 last 141770 rows 171 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (863/863 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (288/1295 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 2.8 | repair_Remaining best 203113 last 203113 rows 112 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (1995/1995 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 7.3 | last meaningful line 0.1 h ago (11336/11336 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 7.2 | last meaningful line 0.2 h ago (11150/11150 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t2-724611 | ot_s81_etile__t2 | 5_1_grt | 0.5 | last meaningful line -0.0 h ago (1545/1545 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t5-725968 | ot_s81_etile__t5 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (1729/1752 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-r8c9.ctl-1793255 | r8c9.ctl | reg_fanout | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-r8c9.li-1792472 | r8c9.li | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 3.9 | last meaningful line 0.1 h ago (5930/5930 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (6154/6154 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (5787/5787 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | hat_gate_before_FF | 4.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (6081/6081 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | tt_setup_repair | 4.1 | repair_TNS best 13556.9 last 13556.9 rows 657 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 6.9 | drt_violations best 73112 last 73112 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (9110/9110 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | tt_setup_repair | 3.7 | repair_Viol best 1244 last 1244 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | otc-292611-1548 | 292611 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_1817240_ff_77059 | so_1817240_ff_77059 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_1817240_tt_77059 | so_1817240_tt_77059 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2567929_pg_40794 | so_2567929_pg_40794 | signoff_bind | 0.5 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | hat_gate_before_FF | 3.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | hat_gate_before_TT | 3.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 10.7 | last meaningful line 0.2 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 10.3 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 8.2 | last meaningful line 0.5 h ago (286/287 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 8.1 | last meaningful line 0.8 h ago (278/279 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 11.1 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 14.5 | last meaningful line 2.3 h ago (293/1300 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 9.9 | drt_violations best 57936 last 57936 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-1465019 | kv3_hgi | 3_3_place_gp | 1.1 | overflow best 0.2902 last 0.2902 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81_etile__t3-1428952 | ot_s81_etile__t3 | 6_report | 1.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-1417220 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-1556254 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.5 | overflow best 0.2998 last 0.5028 rows 267 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 10.3 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | pregrt_ff_hold | 6.7 | last meaningful line 0.0 h ago (881/881 lines) | YOUNG: evidence 0.5 h < 2.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | tt_setup_repair | 6.7 | repair_TNS best 82.757 last 82.757 rows 717 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 8.1 | last meaningful line 0.6 h ago (284/285 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 5.3 | last meaningful line 0.3 h ago (9262/9262 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 8.0 | last meaningful line 0.8 h ago (153/153 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_FF | 19.1 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2572862-19712 | 2572862 | job_fresh_1 | 0.7 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | postplace_setup | 1.3 | last meaningful line 0.7 h ago (43/43 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 19.1 | repair_Violations best 57645 last 57712 rows 51 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (663/663 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 6.3 | last meaningful line 4.8 h ago (56/67 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 2.1 | last meaningful line 0.5 h ago (56/58 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 4.1 | repair_TNS best 2.87359e+06 last 2.87359e+06 rows 246 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | generate_abstract | 4.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 15.7 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | postcts_gate_TT | 1.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 13.9 | last meaningful line 0.1 h ago (300/301 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | stage_odb_guard | 3.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | stage_odb_guard | 3.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 5_1_grt | 3.1 | repair_Remaining best 124587 last 124587 rows 63 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 7.1 | last meaningful line 0.5 h ago (38452/38452 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | postplace_setup | 1.8 | last meaningful line 0.5 h ago (43/43 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | stage_odb_guard | 2.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | stage_odb_guard | 2.9 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | stage_odb_guard | 2.8 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_TT | 19.2 | last meaningful line 0.0 h ago (133349/133349 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 8.7 | last meaningful line 0.1 h ago (3195/3201 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 4.9 | last meaningful line 0.2 h ago (255/255 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2941118-5036 | 2941118 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (1277/1279 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-2967560-13226 | 2967560 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3021021-27044 | 3021021 | 5_2_route | 0.9 | last meaningful line 0.2 h ago (251/252 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | svc-arrival-fable-bind23S | svc-arrival-fable-bind23S | et03-stage1.retry.otrun | 0.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-1872728 | kv3_hg_v1p2 | 1_synth | 0.1 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1469445 | kv3_hg_v1p6 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (536/536 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-1966451 | kv3_hgi_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-1860022 | kv3_hgi_v7 | 2_1_floorplan | 0.1 | repair_Viol best 1096 last 1096 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-1469701 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-1269927 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-1545547 | kv3_hub_Wi | 2_1_floorplan | 0.2 | repair_Viol best 2755 last 2755 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-1269062 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-1295298 | kv3_pc_v3 | 2_1_floorplan | 0.3 | repair_Viol best 8506 last 8506 rows 813 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8e-1339981 | kv3_pv_v8e | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7641 last 0.7641 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pve-1323527 | kv3_pve | 3_1_place_gp_skip_io | 0.3 | overflow best 0.789 last 0.815 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_sys_c-1233315 | kv3_sys_c | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 12.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 4.9 | grt_hold_TNS best 0 last 0 rows 2 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | postplace_setup | 7.5 | last meaningful line 7.4 h ago (43/43 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 7.1 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 59 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 23.2 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 7.2 | last meaningful line 0.8 h ago (301/302 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 7.2 | last meaningful line 0.8 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 7.2 | last meaningful line 0.8 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_repair | 2.9 | repair_TNS best 0 last 0 rows 91 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 13.2 | last meaningful line 0.0 h ago (2797/2797 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 70.4 | drt_violations best 168 last 168 rows 20 | before-window best 103391, window best 168 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-kv3_sys_c-1553818 | kv3_sys_c | 3_3_place_gp | 1.0 | overflow best 0 last 0.6788 rows 23 | PROGRESS: overflow reached 0 |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (5491/5491 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 15.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 14.7 | drt_violations best 11482 last 11482 rows 7 | before-window best 182170, window best 11482 | PROGRESS: drt_violations improved 93.7 % in window |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | hold_after_tt_grt | 3.1 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 13.4 | last meaningful line 0.2 h ago (2845/2845 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 13.7 | last meaningful line 0.3 h ago (556/556 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 07:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'GRT-LABEL': 6, 'YOUNG': 139, 'NO-DATA': 18, 'PROGRESS': 21}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 22.6 | drt_violations best 26022 last 26022 rows 11 | before-window best 38489, window best 26022 | R5 iteration 10 report: 137 | DRT-BOX-STALL: iteration 10 report: 13792 of 25559 markers inside one 100 um box at x650 y1200  | CANCELLED |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 5.2 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 22.9 | grt rounds 2 overflow 5:59745 -> 10:53140 | GRT-LABEL: DESIGN-FAIL: overflow 53140 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 13.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 12.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 17.2 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 5.6 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 3.5 | last meaningful line 0.1 h ago (1332/1332 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_3 | codex2-headdie-route-t23_3 | drt | 1.0 | last meaningful line 0.0 h ago (783/783 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_15 | codex2-headdie-route-t24_15 | drt | 0.2 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_19 | codex2-headdie-route-t24_19 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_2 | codex2-headdie-route-t24_2 | drt | 0.4 | last meaningful line 0.0 h ago (778/778 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_1 | codex2-headdie-route-t25_1 | drt | 0.4 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_17 | codex2-headdie-route-t25_17 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t25_20 | codex2-headdie-route-t25_20 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_2 | codex2-headdie-route-t26_2 | drt | 0.6 | last meaningful line 0.0 h ago (566/566 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_27 | codex2-headdie-route-t26_27 | drt | 0.4 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t26_6 | codex2-headdie-route-t26_6 | drt | 0.3 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t27_1 | codex2-headdie-route-t27_1 | drt | 0.2 | last meaningful line 0.0 h ago (568/568 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | tt_setup_repair_grt | 14.4 | repair_Violations best 262 last 1888 rows 29 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | tt_setup_repair_grt | 6.3 | repair_Remaining best 185340 last 185340 rows 131 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 7.5 | drt_violations best 11741 last 11741 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1837/1837 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | postcts_gate_TT | 7.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | hat_gate_after_FF | 7.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 11.6 | last meaningful line 0.8 h ago (280/1313 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 7.4 |  | NO-DATA: no log found |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 1.2 | overflow best 0.2996 last 0.6124 rows 81 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1721699-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.9 | LEC last write 0.0 h ago | YOUNG: evidence 0.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289 | kvcore-qkd_ectlk_q0__216x172.8_ | 3_3_place_gp | 1.2 | overflow best 0.3043 last 0.4049 rows 96 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q0__216x172.8_-1732289-lec | kvcore-qkd_ectlk_q0__216x172.8_ | lec | 0.9 | LEC last write 0.0 h ago | YOUNG: evidence 0.9 h < 6 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-1722248 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (1936/1944 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q1__243.648x172.8_-2608540 | kvcore-qkd_ectlk_q1__243.648x172.8_ | 3_3_place_gp | 0.6 | overflow best 0.2098 last 0.2098 rows 56 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1733239 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_3_place_gp | 1.2 | overflow best 0.2944 last 0.2944 rows 131 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-1731023 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 1.2 | overflow best 0.3082 last 0.6025 rows 149 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | kvcore-qkd_ectlk_q3__216x172.8_-2606956 | kvcore-qkd_ectlk_q3__216x172.8_ | 3_3_place_gp | 0.6 | overflow best 0.3099 last 0.4187 rows 58 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | otc-2195299-14544 | 2195299 | route | 0.9 | last meaningful line 0.3 h ago (188/188 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 3.5 | last meaningful line 2.3 h ago (203/207 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1816/1849 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (1798/1813 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 6.1 | last meaningful line 0.0 h ago (7770/7770 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (6092/6092 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (9144/9144 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 2.2 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | eco2-fin-736491 | eco2-fin | 5_3_fillcell | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-142390-11117 | 142390 | macros_only_2 | 0.6 | last meaningful line 0.0 h ago (785/785 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-16338-29606 | 16338 | 5_2_route | 0.7 | drt_violations best 42332 last 42332 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 6.2 | drt_violations best 331 last 331 rows 8 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | otc-40128-31133 | 40128 | 5_2_route | 0.7 | drt_violations best 22613 last 22613 rows 2 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | otc-40848-2908 | 40848 | 5_2_route | 0.7 | drt_violations best 22613 last 22613 rows 2 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | otc-504682-19051 | 504682 | route | 0.2 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-506249-15909 | 506249 | route | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-536785-7718 | 536785 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-566091-27986 | 566091 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-566101-30783 | 566101 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-566362-17346 | 566362 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-574288-5116 | 574288 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-575514-10882 | 575514 | parent | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-58597-23184 | 58597 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-738754-454 | 738754 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-744042-14243 | 744042 | parent | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-770241-17161 | 770241 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-770704-32656 | 770704 | parent | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-774264-12113 | 774264 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-781132-12324 | 781132 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-781917-29892 | 781917 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-790890-6830 | 790890 | parent | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-802344-179 | 802344 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_272656_pg_62103 | so_272656_pg_62103 | pg_check | 0.2 | last meaningful line 0.2 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t2_2 | codex2-headdie-route-t2_2 | drt | 0.9 | last meaningful line 0.0 h ago (764/764 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_2 | codex2-headdie-route-t3_2 | drt | 0.2 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_23 | codex2-headdie-route-t3_23 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t3_27 | codex2-headdie-route-t3_27 | drt | 0.0 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-128105 | bk_sel__t2 | 2_1_floorplan | 0.1 | repair_Viol best 284 last 284 rows 269 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_2_route | 6.5 | last meaningful line 0.2 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (272/1282 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | hat_gate_before_FF | 3.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (282/284 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | postcts_gate_TT | 3.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (284/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 6.8 | last meaningful line 0.1 h ago (11316/11316 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 6.7 | last meaningful line 0.2 h ago (11118/11118 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | tt_setup_repair | 2.4 | repair_Viol best 825 last 825 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (5899/5899 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 4.1 | last meaningful line 0.2 h ago (5965/5965 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (5732/5732 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | tt_setup_repair_grt | 4.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (2163/2207 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | tt_setup_repair | 4.0 | repair_Violations best 518 last 518 rows 12 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (5968/5968 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (5803/5803 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 6.4 | drt_violations best 73112 last 73112 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 2.2 | last meaningful line 0.1 h ago (9058/9058 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (4700/4700 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-141440-31979 | 141440 | after.client | 1.5 | last meaningful line 1.0 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-1609535-4116 | 1609535 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-292611-1548 | 292611 | gen_lint_yosys | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1760238_pg_48596 | so_1760238_pg_48596 | signoff_cur | 1.6 |  | NO-DATA: empty log |  |
| epyc7 | so_2567929_pg_40794 | so_2567929_pg_40794 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_65269_pg_58132 | so_65269_pg_58132 | signoff_s1 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | tt_setup_repair_grt | 3.0 | repair_Remaining best 202767 last 202767 rows 113 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | tt_setup_repair_grt | 3.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_2_route | 10.2 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 9.8 | drt_violations best 54646 last 54646 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 7.7 | last meaningful line 0.5 h ago (284/285 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 7.6 | last meaningful line 0.5 h ago (276/277 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 10.6 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 14.0 | last meaningful line 1.8 h ago (293/1299 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_2_route | 9.4 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-1465019 | kv3_hgi | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_sys_c-1553818 | kv3_sys_c | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_etile__t3-1428952 | ot_s81_etile__t3 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (1239/1240 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-1417220 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2465668 | ot_s81sl_leaf__t10 | 3_3_place_gp | 1.9 | overflow best 0.1994 last 0.1994 rows 264 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-1556254 | ot_s81sl_leaf__t3 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9185 last 0.9353 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-347725 | ot_s81sl_leaf__t53 | 3_3_place_gp | 1.0 | overflow best 0.2998 last 0.6091 rows 136 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_2_route | 9.8 | last meaningful line 0.3 h ago (147/147 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | pregrt_ff_hold | 6.2 | last meaningful line -0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | tt_setup_repair | 6.2 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 7.6 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 4.8 | last meaningful line 0.3 h ago (9258/9258 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 5_1_grt | 15.0 | last meaningful line 0.5 h ago (153/153 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 7.5 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | postcts_gate_TT | 18.6 | last meaningful line 0.2 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1933880-27221 | 1933880 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2572862-19712 | 2572862 | fresh | 0.2 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2581682-2488 | 2581682 | fresh | 0.2 | last meaningful line 0.1 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-2684507 | cbn_q00 | 3_3_place_gp | 0.6 | overflow best 0.5578 last 0.5578 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-2429441 | cbn_q01 | postplace_setup | 0.8 | last meaningful line 0.7 h ago (43/43 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 18.6 | repair_Violations best 88762 last 88762 rows 17 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 5.8 | last meaningful line 4.3 h ago (56/66 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_2_tapbal_grt | 1.6 | last meaningful line 0.0 h ago (56/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | tt_setup_repair | 3.6 | repair_TNS best 2.97987e+06 last 2.97987e+06 rows 137 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 5_2_route | 3.6 | drt_violations best 22898 last 22898 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 15.2 | drt_violations best 151586 last 151586 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2150866 | ot_s81sl_leaf__t74 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1791/1791 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_2_route | 13.4 | last meaningful line 0.3 h ago (296/297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | stage_odb_guard | 2.5 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | stage_odb_guard | 2.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | hat_gate_before_FF | 2.6 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | hold_after_tt_grt | 2.6 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 6.6 | last meaningful line 2.1 h ago (38452/38452 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-1791025 | sle_stm_v1 | postplace_setup | 1.3 | last meaningful line 1.2 h ago (43/43 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | stage_odb_guard | 1.6 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | stage_odb_guard | 2.4 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | stage_odb_guard | 2.3 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | tt_setup_measure_grt | 2.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_TT | 18.7 | last meaningful line 0.3 h ago (1775/1775 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 4.4 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 3.9 | drt_violations best 106532 last 106532 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | otc-2157074-13826 | 2157074 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2941118-5036 | 2941118 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (1165/1165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2967080-21082 | 2967080 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2967560-13226 | 2967560 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-3021021-27044 | 3021021 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (245/246 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 12.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 6.5 | last meaningful line 0.3 h ago (6041/6041 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (5961/5961 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 6.7 | last meaningful line 0.1 h ago (7305/7305 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 7.0 | last meaningful line 0.2 h ago (5677/5677 lines) | PROGRESS: log still growing |  |
| epyc10 | kvcore-qkd_ectlk_q2__243.648x172.8_-1730106 | kvcore-qkd_ectlk_q2__243.648x172.8_ | 3_5_place_dp | 1.2 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 13.3 | drt_violations best 334 last 334 rows 5 | before-window best 102998, window best 334 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 6.6 | drt_violations best 96 last 96 rows 1 | before-window best 96, window best 96 | PROGRESS: drt_violations: active iteration at 59 < best completed total 96 (in-iteration D |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 16.5 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 22.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 6.7 | last meaningful line 1.2 h ago (299/300 lines) | PROGRESS: log still growing |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 18.5 | drt_violations best 6 last 7 rows 26 | before-window best 51788, window best 6 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 6.7 | last meaningful line 0.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 6.7 | last meaningful line 0.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 6.7 | last meaningful line 0.3 h ago (776/776 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 12.7 | last meaningful line 0.2 h ago (2773/2773 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 69.9 | drt_violations best 381 last 1558 rows 18 | before-window best 103391, window best 381 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 6.2 | last meaningful line 0.1 h ago (5470/5470 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 14.2 | drt_violations best 11898 last 11898 rows 6 | before-window best 182170, window best 11898 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 8.2 | grt_hold_TNS best 0 last 0 rows 2 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 12.9 | repair_TNS best 5112.16 last 5112.16 rows 3 | before-window best 5266.82, window best 5112.16 | PROGRESS: repair_TNS improved 2.9 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 13.2 | last meaningful line 0.4 h ago (509/509 lines) | PROGRESS: log still growing |  |

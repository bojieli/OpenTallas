# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 06:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 13, 'YOUNG': 129, 'NO-DATA': 25, 'KEEP': 1, 'PROGRESS': 21}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 25.8 | last meaningful line 24.3 h ago (56/529 lines) | NO-PROGRESS: no new non-iteration log line for 24.3 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 6.4 | last meaningful line 6.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORTED (cancel next pass) |
| epyc10 | otc-3273970-31840 | 3273970 | run | 9.8 | last meaningful line 9.5 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.4 | last meaningful line 15.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 18.5 | last meaningful line 16.5 h ago (56/518 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 12.7 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 3.4 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 23.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 12.0 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 10.1 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 10.8 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 11.7 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:58017 -> 10:8012 | GRT-LABEL: DESIGN-FAIL: overflow 8012 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 17.1 | grt rounds 2 overflow 5:20648 -> 10:14535 | GRT-LABEL: DESIGN-FAIL: overflow 14535 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 11.4 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 15.7 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 4.1 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 15.9 | grt rounds 2 overflow 5:82202 -> 10:57772 | GRT-LABEL: DESIGN-FAIL: overflow 57772 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t20_3 | codex2-headdie-route-t20_3 | drt | 1.6 | last meaningful line 0.0 h ago (1327/1327 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 1.8 | last meaningful line 0.1 h ago (784/784 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_25 | codex2-headdie-route-t21_25 | drt | 1.1 | last meaningful line 0.0 h ago (817/817 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 1.3 | last meaningful line 0.0 h ago (766/766 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_1 | codex2-headdie-route-t22_1 | drt | 2.2 | last meaningful line 0.0 h ago (1172/1172 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_19 | codex2-headdie-route-t22_19 | drt | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_22 | codex2-headdie-route-t22_22 | drt | 0.0 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_12 | codex2-headdie-route-t23_12 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_16 | codex2-headdie-route-t23_16 | drt | 0.0 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_6 | codex2-headdie-route-t23_6 | drt | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_10 | codex2-headdie-route-t24_10 | drt | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t24_14 | codex2-headdie-route-t24_14 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 5.8 | drt_violations best 11741 last 11741 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 2.6 | repair_TNS best 247561 last 247561 rows 949 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (5839/5840 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (5883/5883 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 5.0 | last meaningful line 0.3 h ago (7211/7211 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (5553/5553 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 5.5 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 5.8 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 9.9 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 5.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 4.9 | drt_violations best 96 last 96 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (203/204 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 4.9 | last meaningful line 1.0 h ago (295/296 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | adoring_saha | adoring_saha | global | 0.3 | last meaningful line 0.1 h ago (156/184 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (1866/1870 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (1734/1745 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5915/5916 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (119/119 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 5.9 | last meaningful line 5.8 h ago (2/2 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1986104-18769 | 1986104 | route | 1.8 | last meaningful line 0.2 h ago (251/251 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 5.4 | last meaningful line 2.5 h ago (770/770 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 5.4 | last meaningful line 2.5 h ago (770/770 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 5.4 | last meaningful line 2.5 h ago (770/770 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 5.4 | last meaningful line 2.5 h ago (770/770 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2686948-7201 | 2686948 | merged_1 | 1.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 5.0 | drt_violations best 165962 last 165962 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-2846306-8025 | 2846306 | macros_only.clip | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-2852567-11366 | 2852567 | deck_pin | 0.9 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2934946-23088 | 2934946 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2940426-21092 | 2940426 | signoff | 0.8 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 4.8 | last meaningful line 2.0 h ago (144/144 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-3207178-23848 | 3207178 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3301780-29906 | 3301780 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3605310-7799 | 3605310 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-77526-26025 | 77526 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | vigorous_swirles | vigorous_swirles | 5_2_route | 0.7 | drt_violations best 21711 last 21711 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | beautiful_bouman | beautiful_bouman | 6_report | 0.8 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t27_2 | codex2-headdie-route-t27_2 | drt | 0.3 | last meaningful line 0.0 h ago (608/608 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t27_9 | codex2-headdie-route-t27_9 | drt | 0.1 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t28_13 | codex2-headdie-route-t28_13 | drt | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | postcts_gate_TT | 5.0 | last meaningful line 0.0 h ago (445/445 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5841/5841 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (1843/1882 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-3853307 | cbn_q00 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7056/7056 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6154/6154 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 17.2 | last meaningful line 3.8 h ago (293/1303 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | tt_setup_repair | 2.5 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (11180/11180 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 5.2 | last meaningful line 0.3 h ago (10832/10832 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 21.4 | last meaningful line 3.3 h ago (293/1302 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5716/5716 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-2743924 | serdes__t4 | 3_3_place_gp | 1.5 | overflow best 0.1686 last 0.2267 rows 124 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (5481/5481 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (5870/5870 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (2110/2110 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (9309/9309 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (5818/5818 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (5486/5486 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_2_route | 4.9 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-141001-7032 | 141001 | finalize | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-141440-31979 | 141440 | finalize | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-141638-27858 | 141638 | finalize | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-168522-4704 | 168522 | build_wlockpos | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3823043-4377 | 3823043 | after.client | 0.5 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-51149-24562 | 51149 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 4.1 | last meaningful line 2.3 h ago (144/144 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | so_1760238_pg_48596 | so_1760238_pg_48596 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | 5_1_grt | 1.5 | last meaningful line 0.1 h ago (1823/1823 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | tt_setup_repair_grt | 4.6 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | postcts_gate_TT | 8.7 | last meaningful line 0.0 h ago (1130/1130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 8.3 | last meaningful line 0.2 h ago (282/283 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (272/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_2_route | 6.1 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 9.1 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.5 | last meaningful line 0.2 h ago (293/295 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | postcts_gate_FF | 7.9 | last meaningful line -0.0 h ago (10892/10892 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t10-2465668 | ot_s81sl_leaf__t10 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-3943914 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.6 | overflow best 0.3046 last 0.6321 rows 91 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3945623 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.6 | overflow best 0.3072 last 0.6062 rows 92 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3951742 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.6 | overflow best 0.302 last 0.5993 rows 85 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.6 | overflow best 0.302 last 0.5447 rows 205 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t7-3952162 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.6 | overflow best 0.3116 last 0.65 rows 91 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 8.3 | last meaningful line 0.1 h ago (2828/2860 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.2665 last 0.2665 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (6137/6137 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 4.7 | last meaningful line 0.2 h ago (5616/5616 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 6.1 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (9171/9171 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (5712/5712 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (5388/5388 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (995/1001 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | tt_setup_repair | 8.0 | repair_TNS best 955128 last 955128 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | eco2-base-2972924 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 11.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 25.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-3546031 | cbn_q01 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 21.7 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 17.1 | repair_Remaining best 343654 last 343654 rows 219 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | hat_gate_after_FF | 19.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1440113 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 4.3 | last meaningful line 2.8 h ago (56/64 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-1378641 | hd_lep0N_h | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (7785/7785 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 13.7 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | postcts_gate_FF | 11.9 | last meaningful line 0.2 h ago (1217/1217 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2999236 | sle_ctl | 3_4_place_resized | 1.9 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7187/7187 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7437/7437 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | pregrt_ff_hold | 1.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | pregrt_ff_hold | 1.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_2_route | 5.1 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1478288 | slw_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (6696/6696 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (7412/7412 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8779/8779 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | postcts_gate_FF | 17.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 6.7 | repair_Remaining best 160404 last 160404 rows 301 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 2.9 | last meaningful line 0.4 h ago (247/247 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 2.4 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-3983476-1524 | 3983476 | 5_2_route | 1.2 | drt_violations best 79723 last 79723 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_1308049_ff_51140 | so_1308049_ff_51140 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | so_1308049_tt_51140 | so_1308049_tt_51140 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | 5_2_route | 2.6 | drt_violations best 3352 last 3352 rows 6 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 10.7 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 5.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2196423-10148 | 2196423 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 16.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 4.5 | grt_overflow best 0 last 242 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 11.5 | drt_violations best 21277 last 21277 rows 2 | before-window best 102998, window best 21277 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 14.8 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 21.0 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 16.8 | drt_violations best 592 last 592 rows 11 | before-window best 77351, window best 592 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 21.4 | drt_violations best 32363 last 32363 rows 10 | before-window best 44706, window best 32363 | PROGRESS: drt_violations improved 27.6 % in window |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 10.8 | last meaningful line 0.0 h ago (9629/9629 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | 5_1_grt | 11.2 | grt_hold_TNS best 5022 last 5022 rows 13 | before-window best 18422.4, window best 5022 | PROGRESS: grt_hold_TNS improved 72.7 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 10.8 | last meaningful line 0.1 h ago (1129/1129 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 68.4 | drt_violations best 1357 last 1357 rows 12 | before-window best 156703, window best 1357 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 13.5 | last meaningful line 0.3 h ago (5693/5693 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 21.3 | last meaningful line 0.3 h ago (2248/2248 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 10.2 | last meaningful line 0.1 h ago (434/434 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 12.7 | drt_violations best 16402 last 16402 rows 4 | before-window best 182170, window best 16402 | PROGRESS: drt_violations improved 91.0 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 12.7 | drt_violations best 7194 last 7194 rows 9 | before-window best 182808, window best 7194 | PROGRESS: drt_violations improved 96.1 % in window |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 23.2 | drt_violations best 211801 last 211801 rows 2 | before-window best 363237, window best 211801 | PROGRESS: drt_violations improved 41.7 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 11.4 | last meaningful line 0.1 h ago (2758/2758 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 11.8 | grt_hold_TNS best 145690 last 145690 rows 12 | before-window best 201175, window best 145690 | PROGRESS: grt_hold_TNS improved 27.6 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 11.7 | last meaningful line 0.4 h ago (499/499 lines) | PROGRESS: log still growing |  |

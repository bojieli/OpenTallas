# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 1, 'GRT-LABEL': 13, 'YOUNG': 134, 'NO-DATA': 23, 'KEEP': 1, 'PROGRESS': 21}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 25.6 | last meaningful line 24.1 h ago (56/529 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 6.1 | last meaningful line 6.0 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc10 | otc-3273970-31840 | 3273970 | run | 9.6 | last meaningful line 9.3 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 9.3 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 19.6 | repair_TNS best 2664.41 last 2664.41 rows 868 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -304.10 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.9 | last meaningful line 14.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 18.0 | last meaningful line 16.0 h ago (56/517 lines) | NO-PROGRESS: no new non-iteration log line for 16.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 12.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 3.2 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 22.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 11.5 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 9.6 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 10.3 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 11.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 16.6 | grt rounds 2 overflow 5:20648 -> 10:14535 | GRT-LABEL: DESIGN-FAIL: overflow 14535 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 19.0 | grt rounds 2 overflow 5:7858 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 10.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 15.2 | grt rounds 2 overflow 5:11388 -> 10:3927 | GRT-LABEL: DESIGN-FAIL: overflow 3927 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 3.6 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 15.4 | grt rounds 2 overflow 5:82202 -> 10:57772 | GRT-LABEL: DESIGN-FAIL: overflow 57772 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t20_3 | codex2-headdie-route-t20_3 | drt | 1.4 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 1.5 | last meaningful line 0.0 h ago (774/774 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_2 | codex2-headdie-route-t21_2 | drt | 2.3 | last meaningful line 0.0 h ago (1559/1559 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_25 | codex2-headdie-route-t21_25 | drt | 0.9 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 1.1 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_4 | codex2-headdie-route-t21_4 | drt | 0.7 | last meaningful line 0.0 h ago (910/910 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_1 | codex2-headdie-route-t22_1 | drt | 1.9 | last meaningful line 0.0 h ago (1060/1060 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_15 | codex2-headdie-route-t22_15 | drt | 0.2 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_5 | codex2-headdie-route-t22_5 | drt | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_9 | codex2-headdie-route-t22_9 | drt | 0.0 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t23_19 | codex2-headdie-route-t23_19 | drt | 0.2 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 4.3 | last meaningful line 0.2 h ago (283/1291 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 5.5 | last meaningful line 0.5 h ago (266/267 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | pregrt_ff_hold | 2.4 | repair_TNS best 561130 last 561130 rows 271 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 4.5 | repair_Viol best 2 last 2 rows 4 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 4.7 | last meaningful line 0.3 h ago (5856/5856 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (7211/7211 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (5525/5525 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (162/162 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 5_1_grt | 9.6 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 5.4 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 7.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 4.6 | last meaningful line 0.5 h ago (295/296 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (203/204 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 4.7 | last meaningful line 0.8 h ago (295/296 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 5.4 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | eco2-base-2835843 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | jovial_euclid | jovial_euclid | global | 0.3 | last meaningful line 0.1 h ago (156/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1986104-18769 | 1986104 | route | 1.3 | last meaningful line 0.2 h ago (205/205 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 4.9 | last meaningful line 2.0 h ago (770/770 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 4.9 | last meaningful line 2.0 h ago (770/770 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 4.9 | last meaningful line 2.0 h ago (770/770 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 4.9 | last meaningful line 2.0 h ago (770/770 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2511611-8573 | 2511611 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-2686948-7201 | 2686948 | merged.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 4.5 | drt_violations best 165962 last 165962 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-2846306-8025 | 2846306 | merged.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2852567-11366 | 2852567 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2934946-23088 | 2934946 | deck_pin | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2940426-21092 | 2940426 | signoff | 0.3 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 4.3 | last meaningful line 1.5 h ago (144/144 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-3207178-23848 | 3207178 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-77526-26025 | 77526 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2099135_pg_83000 | so_2099135_pg_83000 | pg_check | 1.1 | last meaningful line 0.6 h ago (10/10 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | vigorous_swirles | vigorous_swirles | detail-admission | 0.2 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | beautiful_bouman | beautiful_bouman | 5_2_route | 0.3 | last meaningful line 0.0 h ago (246/247 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_3 | codex2-headdie-route-t24_3 | drt | 1.4 | last meaningful line 0.0 h ago (959/959 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t26_9 | codex2-headdie-route-t26_9 | drt | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t27_12 | codex2-headdie-route-t27_12 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t27_16 | codex2-headdie-route-t27_16 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | hat_gate_after_TT | 4.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | pregrt_ff_hold | 2.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | tt_setup_repair | 1.3 | repair_TNS best 29871.4 last 29871.4 rows 108 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q01_s2-3365811 | cbf_q01_s2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5667/5667 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (1307/1307 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-3457727 | cbn_q00 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5896/5897 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 16.7 | last meaningful line 3.3 h ago (293/1303 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (6359/6359 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (11014/11014 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (10825/10825 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 20.9 | last meaningful line 2.7 h ago (293/1301 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (5406/5406 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-2743924 | serdes__t4 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.5005 last 0.5005 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (5815/5815 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | pregrt_ff_hold | 2.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (9247/9247 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5534/5534 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (5426/5426 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | postcts_gate_FF | 4.4 | last meaningful line 0.1 h ago (528/528 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | ot-rb-1760238-2-final.drc | ot-rb-1760238-2-final.drc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1673984-17057 | 1673984 | route | 1.7 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-1728859-31625 | 1728859 | route | 1.7 | last meaningful line 0.1 h ago (442/442 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 3.6 | last meaningful line 1.8 h ago (144/144 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | so_3487280_ff_78303 | so_3487280_ff_78303 | 6_report | 0.3 | last meaningful line 0.2 h ago (180/180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3487280_tt_78303 | so_3487280_tt_78303 | 6_report | 0.3 | last meaningful line 0.2 h ago (180/180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | youthful_noyce | youthful_noyce | 6_report | 0.9 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (270/1277 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (291/1298 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (2040/2046 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | postcts_gate_FF | 8.2 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 7.8 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_2_route | 5.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | postcts_gate_FF | 5.6 | last meaningful line -0.0 h ago (27419/27419 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 8.6 | last meaningful line 0.3 h ago (276/277 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.0 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | postcts_gate_TT | 7.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3950564 | ot_s81sl_kv_leaf__t5 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-3943914 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.1 | overflow best 0.5829 last 0.584 rows 16 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3945623 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.1 | overflow best 0.3982 last 0.3982 rows 34 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3951742 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.1 | overflow best 0.4501 last 0.4501 rows 32 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 3_3_place_gp | 1.1 | overflow best 0.305 last 0.5601 rows 120 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t7-3952162 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.5 h ago (290/290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 7.8 | last meaningful line 0.0 h ago (2754/2754 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9506 last 0.9506 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 4.2 | last meaningful line 0.2 h ago (6106/6106 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (5588/5588 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_2_route | 5.6 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.2 h ago (9144/9144 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (5683/5683 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 4.2 | last meaningful line 0.2 h ago (5321/5321 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 13.0 | repair_TNS best 1511.77 last 1511.77 rows 226 | YOUNG: current repair table younger than 2 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 5_1_grt | 5.5 | last meaningful line 0.2 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 25.0 |  | NO-DATA: no log found |  |
| epyc8 | so_454596_pg_47390 | so_454596_pg_47390 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4072230 | cbn_q00 | 3_3_place_gp | 0.7 | overflow best 0.3068 last 0.3077 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-3546031 | cbn_q01 | 3_3_place_gp | 1.1 | overflow best 0.3065 last 0.3076 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 21.2 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-4011619 | hd_lep0N | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 3.8 | last meaningful line 2.3 h ago (56/63 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-4002862 | hd_lep0N_h | 3_3_place_gp | 0.7 | overflow best 0.2062 last 0.2062 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kit-2703001 | kit | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (7611/7611 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 13.2 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | abstract_exact | 11.0 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | postcts_gate_FF | 11.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2999236 | sle_ctl | 3_3_place_gp | 1.4 | overflow best 0.2382 last 0.6393 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-262413 | sle_st_a_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (7068/7068 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7347/7347 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5782/5782 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5467/5467 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_2_route | 4.6 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-2848381 | sle_stm_v1 | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-384835 | slw_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6599/6599 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-466875 | slw_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (7305/7305 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (8639/8639 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | hat_gate_after_FF | 16.7 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3104705 | slw_su_c | 3_4_place_resized | 1.4 | last meaningful line 0.1 h ago (469/469 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2744295 | slw_su_c | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 6.2 | repair_Remaining best 348404 last 348404 rows 113 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 2.4 | last meaningful line 0.4 h ago (245/245 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-3983476-1524 | 3983476 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (255/256 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-769761-31314 | 769761 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | detail-admission | 2.1 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 10.2 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3717686-6765 | 3717686 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 16.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 11.3 | drt_violations best 21277 last 21277 rows 2 | before-window best 102998, window best 21277 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 14.5 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 20.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 16.5 | drt_violations best 1085 last 1085 rows 10 | before-window best 77351, window best 1085 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 16.6 | last meaningful line 0.2 h ago (3914/3914 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 20.9 | drt_violations best 32363 last 32363 rows 10 | before-window best 50399, window best 32363 | PROGRESS: drt_violations improved 35.8 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 10.3 | last meaningful line 0.0 h ago (9597/9597 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 10.7 | repair_TNS best 5860.57 last 5860.57 rows 3 | before-window best 6026.92, window best 5860.57 | PROGRESS: repair_TNS improved 2.8 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 10.3 | drt_violations best 9756 last 9756 rows 8 | before-window best 216361, window best 9756 | PROGRESS: drt_violations improved 95.5 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 67.9 | drt_violations best 2384 last 2384 rows 11 | before-window best 156703, window best 2384 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 7.5 | last meaningful line 0.0 h ago (8369/8369 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 20.8 | last meaningful line 0.0 h ago (2200/2200 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 9.7 | last meaningful line 0.4 h ago (388/388 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 12.2 | drt_violations best 38496 last 38496 rows 3 | before-window best 182170, window best 38496 | PROGRESS: drt_violations improved 78.9 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 12.2 | drt_violations best 7811 last 7811 rows 8 | before-window best 182808, window best 7811 | PROGRESS: drt_violations improved 95.7 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 16.6 | last meaningful line 0.3 h ago (8402/8402 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 22.7 | drt_violations best 211801 last 211801 rows 2 | before-window best 363237, window best 211801 | PROGRESS: drt_violations improved 41.7 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 10.9 | repair_TNS best 7993.1 last 7993.1 rows 7 | before-window best 8630.78, window best 7993.1 | PROGRESS: repair_TNS improved 7.4 % in window |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 11.3 | grt_hold_TNS best 148023 last 148023 rows 11 | before-window best 209780, window best 148023 | PROGRESS: grt_hold_TNS improved 29.4 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 11.2 | last meaningful line 0.1 h ago (497/497 lines) | PROGRESS: log still growing |  |

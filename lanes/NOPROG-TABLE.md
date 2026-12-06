# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 126, 'NO-DATA': 26, 'KEEP': 1, 'PROGRESS': 26}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 25.1 | last meaningful line 23.7 h ago (56/528 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | otc-3273970-31840 | 3273970 | run | 9.1 | last meaningful line 8.8 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | tt_setup_repair | 19.1 | repair_TNS best 173170 last 173170 rows 77 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -304.10 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 16.4 | last meaningful line 14.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 17.5 | last meaningful line 15.5 h ago (56/516 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 11.9 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 2.7 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 22.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 11.0 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_1_grt | 4.0 | grt rounds 2 overflow 5:2501 -> 10:2024 | GRT-LABEL: DESIGN-FAIL: overflow 2024 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 9.1 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 9.8 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 10.7 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-27320 | cbn_q00 | 5_1_grt | 0.5 | grt rounds 2 overflow 5:58017 -> 10:8012 | GRT-LABEL: DESIGN-FAIL: overflow 8012 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 16.1 | grt rounds 2 overflow 5:20648 -> 10:14535 | GRT-LABEL: DESIGN-FAIL: overflow 14535 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 18.5 | grt rounds 2 overflow 5:7858 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 3.1 | grt rounds 2 overflow 5:18339 -> 10:14253 | GRT-LABEL: DESIGN-FAIL: overflow 14253 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 16.2 | grt rounds 2 overflow 5:4118 -> 10:1407 | GRT-LABEL: DESIGN-FAIL: overflow 1407 at round 10 > 1000 |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 14.9 | grt rounds 2 overflow 5:82202 -> 10:57772 | GRT-LABEL: DESIGN-FAIL: overflow 57772 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t20_3 | codex2-headdie-route-t20_3 | drt | 0.9 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 1.0 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_2 | codex2-headdie-route-t21_2 | drt | 1.8 | last meaningful line 0.0 h ago (1222/1222 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_25 | codex2-headdie-route-t21_25 | drt | 0.4 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_27 | codex2-headdie-route-t21_27 | drt | 1.6 | last meaningful line 0.0 h ago (1132/1132 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_3 | codex2-headdie-route-t21_3 | drt | 0.6 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_4 | codex2-headdie-route-t21_4 | drt | 0.2 | last meaningful line 0.0 h ago (561/561 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_8 | codex2-headdie-route-t21_8 | drt | 0.2 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_1 | codex2-headdie-route-t22_1 | drt | 1.4 | last meaningful line 0.0 h ago (790/790 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_10 | codex2-headdie-route-t22_10 | drt | 0.3 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_14 | codex2-headdie-route-t22_14 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_8 | codex2-headdie-route-t22_8 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 5.0 | last meaningful line 0.5 h ago (264/265 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (9050/9050 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (167/167 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 4.2 | last meaningful line 0.1 h ago (5821/5821 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (7183/7183 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (5255/5255 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | hat_gate_before_FF | 5.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 5.6 | last meaningful line 5.5 h ago (3/3 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 4.1 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 1.0 | last meaningful line 0.2 h ago (153/153 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 4.2 | last meaningful line 0.8 h ago (293/294 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | tt_setup_repair | 0.8 | repair_TNS best 132434 last 132434 rows 155 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | tt_setup_repair | 0.8 | repair_TNS best 204921 last 204921 rows 163 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | merged_gds_drc | 3.1 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2693323 | slw_fe_v1 | postplace_setup | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eager_diffie | eager_diffie | monitor | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 4.9 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1986104-18769 | 1986104 | route | 0.8 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 4.4 | last meaningful line 1.5 h ago (770/770 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 4.4 | last meaningful line 1.5 h ago (770/770 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 4.4 | last meaningful line 1.5 h ago (770/770 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 4.4 | last meaningful line 1.5 h ago (770/770 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | otc-2312597-27490 | 2312597 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2511611-8573 | 2511611 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2686948-7201 | 2686948 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | run | 4.0 | last meaningful line 2.5 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | run | 4.0 | last meaningful line 2.5 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 4.0 | drt_violations best 165962 last 165962 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-2916774-18637 | 2916774 | run | 3.9 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 3.8 | last meaningful line 1.0 h ago (144/144 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | otc-77526-26025 | 77526 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | so_1391644_pg_11450 | so_1391644_pg_11450 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2099135_pg_83000 | so_2099135_pg_83000 | pg_check | 0.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_2463436_pg_4249 | so_2463436_pg_4249 | merged_gds_drc | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | amazing_curran | amazing_curran | generate_abstract | 1.3 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_3 | codex2-headdie-route-t24_3 | drt | 0.9 | last meaningful line 0.0 h ago (735/735 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t25_8 | codex2-headdie-route-t25_8 | drt | 0.1 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t26_11 | codex2-headdie-route-t26_11 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t26_15 | codex2-headdie-route-t26_15 | drt | 0.0 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | distracted_mahavira | distracted_mahavira | 6_report | 1.0 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | tt_setup_repair | 1.6 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5652/5652 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | pregrt_ff_hold | 1.1 | repair_TNS best 196159 last 196159 rows 379 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 16.2 | last meaningful line 2.7 h ago (293/1302 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (6256/6256 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (10875/10875 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (10647/10647 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 20.4 | last meaningful line 2.2 h ago (293/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t4-2743924 | serdes__t4 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5436/5436 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (6378/6378 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7590/7590 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (9217/9217 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5118/5118 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | postcts_gate_TT | 3.9 | last meaningful line 0.1 h ago (1026/1026 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1760238-2-final.drc | ot-rb-1760238-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1635549-22155 | 1635549 | signoff_bind | 4.3 |  | NO-DATA: empty log |  |
| epyc7 | otc-1673984-17057 | 1673984 | route | 1.2 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1728859-31625 | 1728859 | route | 1.2 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 6_report | 16.1 | last meaningful line 1.5 h ago (146/146 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 3.1 | last meaningful line 1.2 h ago (144/144 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | youthful_noyce | youthful_noyce | 5_2_route | 0.4 | drt_violations best 3035 last 3035 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-4188930 | cbf_q00 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 5_1_grt | 3.6 | repair_Remaining best 141541 last 141541 rows 184 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (1993/2032 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_2_route | 7.3 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | postcts_gate_TT | 5.2 | last meaningful line 0.0 h ago (874/874 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | postcts_gate_TT | 5.1 | last meaningful line 0.0 h ago (718/718 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 8.1 | last meaningful line 0.3 h ago (270/271 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (1937/1952 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t5-3950564 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 0.6 | overflow best 0.7769 last 0.7779 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t13-3943914 | ot_s81sl_leaf__t13 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (350/350 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-3945623 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t3-3951742 | ot_s81sl_leaf__t3 | 3_2_place_iop | 0.6 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-3948511 | ot_s81sl_leaf__t5 | 3_3_place_gp | 0.6 | overflow best 0.6279 last 0.6323 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t7-3952162 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (164/164 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-3957607 | serdes__t3 | 2_3_floorplan_tapcell | 0.6 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 3.7 | last meaningful line 0.2 h ago (6058/6058 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 3.7 | last meaningful line 0.2 h ago (5538/5538 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | postcts_gate_TT | 5.1 | last meaningful line -0.0 h ago (51351/51351 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (8791/8791 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 2.4 | last meaningful line 0.3 h ago (5622/5622 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (5247/5247 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | ot-rb-454596-1-seed.drc | ot-rb-454596-1-seed.drc | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2584902-30613 | 2584902 | shorts | 1.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 24.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3982395-14494 | 3982395 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-4072230 | cbn_q00 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__clab6e67f2-3546031 | cbn_q01 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8753 last 0.8753 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 20.7 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-4011619 | hd_lep0N | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6833 last 0.7403 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 3.3 | last meaningful line 1.8 h ago (56/62 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-4002862 | hd_lep0N_h | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3958298 | hd_lep0N_w | 3_3_place_gp | 0.3 | overflow best 0.725 last 0.725 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kit-2703001 | kit | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (7303/7303 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 8745.23 last 8745.23 rows 594 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 12.7 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | abstract_exact | 10.5 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | postcts_gate_TT | 10.9 | last meaningful line 0.0 h ago (2446/2446 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2999236 | sle_ctl | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7617 last 0.7617 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 14.7 | last meaningful line 0.7 h ago (315/1334 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-66775 | sle_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-53312 | sle_st_a_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-52724 | sle_st_a_v2 | 4_1_cts | 0.1 | last meaningful line -0.0 h ago (2625/2625 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | postcts_gate_FF | 4.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-2848381 | sle_stm_v1 | 3_3_place_gp | 1.0 | overflow best 0.2715 last 0.2715 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3648977 | slw_st_a_v1 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-3916381 | slw_st_a_v2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (8554/8554 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3104705 | slw_su_c | 3_3_place_gp | 0.9 | overflow best 0.3227 last 0.3227 rows 24 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2744295 | slw_su_c | 3_3_place_gp | 1.1 | overflow best 0.1992 last 0.1992 rows 42 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_1_grt | 5.7 | last meaningful line 0.2 h ago (280/1293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 1.9 | last meaningful line 0.2 h ago (243/243 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 1.4 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3983476-1524 | 3983476 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (245/246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_83494_pg_26571 | so_83494_pg_26571 | pg_check | 0.1 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | detail-admission | 1.6 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 9.7 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | so_745353_ff_44580 | so_745353_ff_44580 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_745353_tt_44580 | so_745353_tt_44580 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 15.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | pregrt_ff_hold | 9.1 | repair_TNS best 0 last 0 rows 88 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 10.8 | drt_violations best 21277 last 21277 rows 2 | before-window best 102998, window best 21277 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 14.0 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 20.2 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 16.0 | drt_violations best 1839 last 1839 rows 7 | before-window best 314981, window best 1839 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 16.1 | last meaningful line 0.1 h ago (3904/3904 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 20.4 | drt_violations best 32363 last 32363 rows 10 | before-window best 64093, window best 32363 | PROGRESS: drt_violations improved 49.5 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 9.8 | last meaningful line 0.0 h ago (9342/9342 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 10.2 | repair_TNS best 6305.41 last 6305.41 rows 10 | before-window best 7142.81, window best 6305.41 | PROGRESS: repair_TNS improved 11.7 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 9.8 | last meaningful line 0.1 h ago (1017/1017 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 67.4 | drt_violations best 3504 last 3504 rows 10 | before-window best 538865, window best 3504 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 11.5 | last meaningful line 0.3 h ago (2332/2332 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 12.5 | repair_TNS best 32881.1 last 32881.1 rows 4901 | before-window best 1.27265e+06, window best 32881.1 | PROGRESS: repair_TNS improved 97.4 % in window |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | pregrt_ff_hold | 5.0 | repair_TNS best 0 last 0 rows 280 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 7.0 | last meaningful line 0.1 h ago (8098/8098 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 20.3 | last meaningful line 0.0 h ago (2186/2186 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 9.2 | last meaningful line 0.2 h ago (386/386 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 11.7 | drt_violations best 38496 last 38496 rows 3 | before-window best 182170, window best 38496 | PROGRESS: drt_violations improved 78.9 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 11.7 | drt_violations best 8664 last 8664 rows 7 | before-window best 182808, window best 8664 | PROGRESS: drt_violations improved 95.3 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 16.1 | last meaningful line 0.1 h ago (8241/8241 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 22.2 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 244847 < best completed total 363237 (in-ite |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 10.4 | last meaningful line 0.2 h ago (2725/2725 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 10.8 | last meaningful line 0.3 h ago (2580/2580 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | 5_2_route | 10.7 | drt_violations best 295267 last 295267 rows 2 | before-window best 751069, window best 295267 | PROGRESS: drt_violations improved 60.7 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 26.3 | drt_violations best 9 last 9 rows 36 | before-window best 30579, window best 9 | PROGRESS: drt_violations improved 100.0 % in window |  |

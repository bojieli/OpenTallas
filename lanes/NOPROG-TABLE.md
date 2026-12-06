# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 04:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 12, 'YOUNG': 123, 'NO-DATA': 23, 'KEEP': 1, 'PROGRESS': 25}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 24.3 | last meaningful line 23.0 h ago (56/528 lines) | NO-PROGRESS: no new non-iteration log line for 23.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | otc-3273970-31840 | 3273970 | run | 8.3 | last meaningful line 8.0 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.7 | last meaningful line 13.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 16.7 | last meaningful line 14.8 h ago (56/515 lines) | NO-PROGRESS: no new non-iteration log line for 14.8 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc9 | otc-138431-5961 | 138431 | grt | 10.1 | repair_TNS best 159520 last 159520 rows 1 | before-window best 159520, window best 159520 | NO-PROGRESS: repair_TNS best 159520 vs 159520 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX2-QCSUC decides; n |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 1.9 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 21.5 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 10.2 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 8.3 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 9.0 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 10.0 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:17523 -> 10:14982 | GRT-LABEL: DESIGN-FAIL: overflow 14982 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 15.3 | grt rounds 2 overflow 5:20648 -> 10:14535 | GRT-LABEL: DESIGN-FAIL: overflow 14535 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 17.7 | grt rounds 2 overflow 5:7858 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 15.4 | grt rounds 2 overflow 5:4118 -> 10:1407 | GRT-LABEL: DESIGN-FAIL: overflow 1407 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t20_1 | codex2-headdie-route-t20_1 | drt | 0.5 | last meaningful line 0.0 h ago (1068/1068 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_2 | codex2-headdie-route-t20_2 | drt | 0.6 | last meaningful line 0.0 h ago (907/907 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_20 | codex2-headdie-route-t20_20 | fresh | 0.4 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_24 | codex2-headdie-route-t20_24 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_3 | codex2-headdie-route-t20_3 | drt | 0.1 | last meaningful line 0.0 h ago (430/430 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_1 | codex2-headdie-route-t21_1 | drt | 0.3 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_13 | codex2-headdie-route-t21_13 | drt | 0.2 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_17 | codex2-headdie-route-t21_17 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_2 | codex2-headdie-route-t21_2 | drt | 1.0 | last meaningful line 0.0 h ago (718/718 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_27 | codex2-headdie-route-t21_27 | drt | 0.8 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_1 | codex2-headdie-route-t22_1 | drt | 0.7 | last meaningful line 0.0 h ago (625/625 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t22_20 | codex2-headdie-route-t22_20 | drt | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | pregrt_ff_hold | 3.0 | repair_TNS best 332644 last 332644 rows 484 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 4.3 | last meaningful line 0.4 h ago (260/261 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8652/8652 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t12-3493048 | serdes__t12 | 4_1_cts | 0.4 | repair_Violations best 702 last 702 rows 6 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (5626/5626 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1621/1621 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1646/1646 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | tt_setup_repair | 8.4 | repair_Violations best 264 last 264 rows 106 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 4.9 | last meaningful line 4.8 h ago (3/3 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 6.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 3.4 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3633230-7949 | 3633230 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 3.4 | last meaningful line 0.5 h ago (291/292 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-2001769 | cbx_q10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-2001629 | cbx_q10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_bftile__t1-3838110 | ot_s81_bftile__t1 | merged_gds_drc | 2.4 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | 5_2_route | 2.4 | drt_violations best 21982 last 21982 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1997299 | sle_hc0 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1010828 | slw_fe_v1 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 4.1 | last meaningful line 4.1 h ago (2/2 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1347925-23156 | 1347925 | extract | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1986104-18769 | 1986104 | route | 0.1 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 3.7 | last meaningful line 0.8 h ago (770/770 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 3.7 | last meaningful line 0.8 h ago (770/770 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 3.7 | last meaningful line 0.8 h ago (770/770 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 3.7 | last meaningful line 0.8 h ago (770/770 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2670556-11555 | 2670556 | merged_2 | 3.3 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | parent_only_2 | 3.2 | last meaningful line 0.0 h ago (1326/1326 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | merged_3 | 3.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (295/296 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-2916774-18637 | 2916774 | run | 3.1 | last meaningful line 1.2 h ago (3/3 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 3.0 | last meaningful line 0.3 h ago (143/143 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | otc-77526-26025 | 77526 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | 5_2_route | 3.7 | drt_violations best 13894 last 13894 rows 7 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | so_1391644_pg_11450 | so_1391644_pg_11450 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | amazing_curran | amazing_curran | 5_2_route | 0.6 | drt_violations best 21174 last 21174 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | codex2-headdie-route-t22_3 | codex2-headdie-route-t22_3 | drt | 1.8 | last meaningful line 0.0 h ago (1069/1069 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_24 | codex2-headdie-route-t24_24 | drt | 0.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_3 | codex2-headdie-route-t24_3 | drt | 0.2 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t24_7 | codex2-headdie-route-t24_7 | drt | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | cranky_khayyam | cranky_khayyam | 6_report | 0.9 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | distracted_mahavira | distracted_mahavira | 5_2_route | 0.3 | last meaningful line 0.0 h ago (244/245 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | hat_gate_before_FF | 3.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6404/6404 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-1923340 | cbf_q11 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4056/4056 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 15.4 | last meaningful line 2.0 h ago (293/1301 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 19.6 | last meaningful line 1.5 h ago (293/1299 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6169/6169 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (7446/7446 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (8782/8782 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (2127/2144 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | ot-rb-1760238-1-seed.drc | ot-rb-1760238-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1635549-22155 | 1635549 | signoff_bind | 3.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-1673984-17057 | 1673984 | route | 0.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1728859-31625 | 1728859 | route | 0.5 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-1760977-6372 | 1760977 | 6_report | 15.4 | last meaningful line 0.8 h ago (146/146 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1775571-3705 | 1775571 | merged_5 | 0.5 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2408367-1055 | 2408367 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 2.3 | last meaningful line 0.5 h ago (143/143 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 7.0 | repair_Remaining best 121079 last 121079 rows 229 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | postcts_gate_TT | 6.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1816/1822 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_1_grt | 4.4 | last meaningful line 0.0 h ago (1738/1756 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_2_route | 7.4 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 10.7 | repair_TNS best 3143.52 last 3143.52 rows 481 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 7.3 | last meaningful line 0.8 h ago (303/1311 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | hat_gate_before_TT | 6.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (5985/5985 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 2.9 | last meaningful line 0.1 h ago (5465/5465 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (1776/1791 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5308/5308 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (5135/5136 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 11.7 | repair_TNS best 254263 last 254263 rows 1778 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 4.3 | last meaningful line 0.2 h ago (7336/7336 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | ot-rb-454596-1-seed.drc | ot-rb-454596-1-seed.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1616417-11565 | 1616417 | signoff-native | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 9.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2584902-30613 | 2584902 | deck_pin | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3386736-25664 | 3386736 | combo | 0.1 | last meaningful line 0.1 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 23.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-492607-24101 | 492607 | route-finish | 1.4 | last meaningful line 0.0 h ago (607/607 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | sad_brattain | sad_brattain | hold | 9.8 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2916495_pg_4041 | so_2916495_pg_4041 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 19.9 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 2.6 | last meaningful line 1.0 h ago (56/60 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kit-2703001 | kit | 4_1_cts | 0.3 | last meaningful line 0.3 h ago (48/48 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 11.9 | last meaningful line 0.2 h ago (278/279 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 6_report | 9.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-2999236 | sle_ctl | 2_1_floorplan | 0.2 | repair_Viol best 2599 last 2599 rows 60 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 13.9 | last meaningful line 0.1 h ago (192/192 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-3018782 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2734402 | sle_st_a_v1 | 3_3_place_gp | 0.3 | overflow best 0.4471 last 0.4687 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2669708 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.4412 last 0.4592 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2820893 | sle_st_a_v2 | 3_3_place_gp | 0.3 | overflow best 0.4828 last 0.4828 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | hat_gate_after_TT | 3.4 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v1__cl27746664-2848381 | sle_stm_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 2.3 | last meaningful line 0.7 h ago (302/1311 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2903654 | slw_st_a_v1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__cl9f076a5c-3209491 | slw_st_a_v2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v2__clf4365a62-2668497 | slw_st_a_v2 | 3_4_place_resized | 0.3 | repair_Remaining best 35312 last 35312 rows 55 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-3104705 | slw_su_c | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-slw_su_c__cl92142dac-2744295 | slw_su_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 1.1 | last meaningful line 0.2 h ago (241/241 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-1655648-9714 | 1655648 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (257/258 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2004435-12668 | 2004435 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (284/284 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | detail-admission | 0.9 | last meaningful line 0.1 h ago (305/305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 8.9 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 14.1 | last meaningful line 1.2 h ago (294/1313 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_3_fillcell | 3.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 15.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 10.0 | drt_violations best 21277 last 21277 rows 2 | before-window best 102998, window best 21277 | PROGRESS: drt_violations improved 79.3 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 13.3 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 19.5 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 15.3 | drt_violations best 7761 last 7761 rows 4 | before-window best 314981, window best 7761 | PROGRESS: drt_violations improved 97.5 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 15.4 | last meaningful line 0.1 h ago (3852/3852 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 19.6 | drt_violations best 32363 last 32363 rows 10 | before-window best 158189, window best 32363 | PROGRESS: drt_violations improved 79.5 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 9.1 | last meaningful line 0.3 h ago (9285/9285 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1270712-2939 | 1270712 | 5_1_grt | 9.4 | grt_hold_TNS best 7709.87 last 7709.87 rows 11 | before-window best 27715.1, window best 7709.87 | PROGRESS: grt_hold_TNS improved 72.2 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 9.0 | drt_violations best 10772 last 10772 rows 6 | before-window best 216361, window best 10772 | PROGRESS: drt_violations improved 95.0 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 66.6 | drt_violations best 5088 last 5088 rows 8 | before-window best 538865, window best 5088 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 18.4 | last meaningful line 0.3 h ago (8330/8330 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (7880/7880 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 19.5 | last meaningful line 0.6 h ago (2131/2131 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 8.5 | last meaningful line 0.4 h ago (382/382 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 11.0 | drt_violations best 54692 last 54692 rows 2 | before-window best 182170, window best 54692 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 10.9 | drt_violations best 9700 last 9700 rows 6 | before-window best 182808, window best 9700 | PROGRESS: drt_violations improved 94.7 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 15.3 | last meaningful line 0.2 h ago (8158/8158 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 21.5 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 255830 < best completed total 363237 (in-ite |  |
| epyc9 | dpkit-ot_s81_spine_h10r2l1__t1-2710839 | ot_s81_spine_h10r2l1__t1 | 3_5_place_dp | 0.3 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | hat_gate_after_TT | 10.2 | last meaningful line 0.3 h ago (37/37 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | pregrt_ff_hold | 4.9 | repair_TNS best 0 last 0 rows 144 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-1013242-1038 | 1013242 | 5_1_grt | 9.6 | grt_hold_TNS best 9953 last 9953 rows 10 | before-window best 32018.6, window best 9953 | PROGRESS: grt_hold_TNS improved 68.9 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 10.0 | last meaningful line 0.2 h ago (445/445 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 25.5 | drt_violations best 9 last 9 rows 29 | before-window best 142073, window best 9 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | abstract_exact | 15.2 | last meaningful line 0.5 h ago (9/9 lines) | PROGRESS: log still growing |  |

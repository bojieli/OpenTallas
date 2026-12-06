# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 03:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 16, 'YOUNG': 123, 'NO-DATA': 26, 'KEEP': 1, 'PROGRESS': 23}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 23.6 | last meaningful line 20.6 h ago (56/526 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | otc-3273970-31840 | 3273970 | run | 7.6 | last meaningful line 7.3 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.9 | last meaningful line 12.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 9.1 | last meaningful line 8.5 h ago (156/223 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 16.0 | last meaningful line 14.0 h ago (56/513 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 10.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 20.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 9.5 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:21199 -> 10:2139 | GRT-LABEL: DESIGN-FAIL: overflow 2139 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 7.6 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 8.3 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 9.2 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:58017 -> 10:8012 | GRT-LABEL: DESIGN-FAIL: overflow 8012 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 6.6 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:17523 -> 10:14982 | GRT-LABEL: DESIGN-FAIL: overflow 14982 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 14.6 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 17.0 | grt rounds 2 overflow 5:7858 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:88240 -> 10:50132 | GRT-LABEL: DESIGN-FAIL: overflow 50132 at round 10 > 1000 |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 17.6 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: overflow 6391 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 1.6 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 14.7 | grt rounds 2 overflow 5:4118 -> 10:1407 | GRT-LABEL: DESIGN-FAIL: overflow 1407 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t18_3 | codex2-headdie-route-t18_3 | drt | 1.3 | last meaningful line 0.0 h ago (1029/1029 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_5 | codex2-headdie-route-t19_5 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_9 | codex2-headdie-route-t19_9 | drt | 0.1 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_17 | codex2-headdie-route-t1_17 | drt | 0.3 | last meaningful line 0.0 h ago (815/815 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_20 | codex2-headdie-route-t1_20 | drt | 0.2 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_24 | codex2-headdie-route-t1_24 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_5 | codex2-headdie-route-t1_5 | drt | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_9 | codex2-headdie-route-t1_9 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_2 | codex2-headdie-route-t21_2 | drt | 0.3 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_23 | codex2-headdie-route-t21_23 | drt | 0.2 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_27 | codex2-headdie-route-t21_27 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t21_6 | codex2-headdie-route-t21_6 | drt | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | tt_setup_repair | 2.3 | repair_TNS best 284268 last 284268 rows 5 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 3.5 | last meaningful line 0.2 h ago (254/255 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 3.0 | last meaningful line 0.1 h ago (150/150 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 3.2 | last meaningful line 0.5 h ago (280/1290 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (1319/1603 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | tt_setup_repair | 7.6 | repair_Violations best 8200 last 8200 rows 16 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 4.1 | last meaningful line 4.0 h ago (3/3 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 5.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 2.6 | last meaningful line 0.7 h ago (283/284 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (207/210 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2899671-13699 | 2899671 | short_scan | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3031365-12456 | 3031365 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-67998-29109 | 67998 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 2.7 | last meaningful line 1.3 h ago (287/288 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | abstract_exact | 9.5 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_h-2213453 | hd_lep0N_h | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (7875/7875 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 4_1_cts | 2.4 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-native59-3181641 | native59 | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_bftile__t1-3838110 | ot_s81_bftile__t1 | merged_gds_drc | 1.6 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3545127 | sle_fw_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1010828 | slw_fe_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 3.4 | last meaningful line 3.3 h ago (2/2 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | eco2-base-425975 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 2.9 | last meaningful line 0.1 h ago (770/770 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 2.9 | last meaningful line 0.1 h ago (770/770 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 2.9 | last meaningful line 0.1 h ago (770/770 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 2.9 | last meaningful line 0.1 h ago (770/770 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-206831-25357 | 206831 | 6_report | 1.2 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2670556-11555 | 2670556 | deck_pin | 2.5 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | macros_only_2 | 2.5 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | deck_pin | 2.5 | last meaningful line 2.1 h ago (1/1 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2916774-18637 | 2916774 | macros_only_1 | 2.4 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 2.3 | last meaningful line 1.3 h ago (132/132 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-3944746-17453 | 3944746 | 6_report | 1.6 | last meaningful line 1.3 h ago (132/132 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-3967795-21482 | 3967795 | route | 1.6 | last meaningful line 0.2 h ago (199/199 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-77526-26025 | 77526 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-943557-27502 | 943557 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | 5_2_route | 2.9 | drt_violations best 15591 last 15591 rows 5 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_26 | codex2-headdie-route-t21_26 | drt | 1.6 | last meaningful line 0.0 h ago (1507/1507 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_2 | codex2-headdie-route-t22_2 | drt | 1.3 | last meaningful line 0.0 h ago (1090/1090 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_3 | codex2-headdie-route-t22_3 | drt | 1.0 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t23_21 | codex2-headdie-route-t23_21 | drt | 0.1 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | cranky_khayyam | cranky_khayyam | 5_2_route | 0.1 | last meaningful line 0.0 h ago (236/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-703900 | cbf_q00_s2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 8.3 | last meaningful line 0.1 h ago (9248/9248 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 14.7 | last meaningful line 1.3 h ago (293/1299 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-glue-898500 | glue | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 18.9 | last meaningful line 0.7 h ago (293/1298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-827208 | sle_su_c | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | hat_gate_before_TT | 2.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-1760238-0-digest | ot-rb-1760238-0-digest | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | otc-1635549-22155 | 1635549 | signoff_bind | 2.8 |  | NO-DATA: empty log |  |
| epyc7 | otc-1760977-6372 | 1760977 | 6_report | 14.6 | last meaningful line 0.1 h ago (145/145 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 1.6 | last meaningful line 1.3 h ago (132/132 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-776060-21443 | 776060 | fresh | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_3338133_pg_63153 | so_3338133_pg_63153 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-1374801 | cbf_q00 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-3494675 | cbf_q01 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-3500399 | cbf_q01_s2 | postplace_setup | 1.2 | last meaningful line -0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-3721053 | cbn_q00 | 3_3_place_gp | 1.1 | overflow best 0.2052 last 0.2052 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (1924/1924 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-3453631 | cbn_q00 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | tt_setup_repair | 2.1 | repair_TNS best 122985 last 122985 rows 61 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (1780/1780 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_1_grt | 3.7 | last meaningful line -0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | postcts_gate_FF | 6.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 10.0 | repair_TNS best 4392.07 last 4392.07 rows 591 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (2066/2098 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_spine_h10r2l1__t1-2205249 | ot_s81_spine_h10r2l1__t1 | 5_1_grt | 1.7 | last meaningful line -0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (2797/2806 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5556/5556 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (5069/5069 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (179/179 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (4900/4900 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 11.0 | repair_TNS best 798606 last 798606 rows 901 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 3.5 | last meaningful line 0.2 h ago (7286/7286 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 5.5 | last meaningful line 1.0 h ago (7234/7234 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | ot-rb-454596-0-digest | ot-rb-454596-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1616417-11565 | 1616417 | qualify-readback | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1698279-15151 | 1698279 | check | 0.1 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1698282-10364 | 1698282 | run | 0.1 | last meaningful line 0.0 h ago (24322/24322 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1698342-3733 | 1698342 | run | 0.1 | last meaningful line 0.0 h ago (24322/24322 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1698343-16638 | 1698343 | check | 0.1 | last meaningful line 0.1 h ago (304/304 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1702489-3879 | 1702489 | run | 0.1 | last meaningful line 0.0 h ago (24336/24336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1702492-5651 | 1702492 | run | 0.1 | last meaningful line 0.0 h ago (24336/24336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1702503-30118 | 1702503 | run | 0.1 | last meaningful line 0.0 h ago (24336/24336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1702504-5674 | 1702504 | run | 0.1 | last meaningful line 0.0 h ago (24336/24336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1834046-27678 | 1834046 | route-finish | 1.9 | last meaningful line 0.0 h ago (722/722 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-1901551-6333 | 1901551 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1902313-2836 | 1902313 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 23.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-492607-24101 | 492607 | route-finish | 0.6 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_644544_pg_87624 | so_644544_pg_87624 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 19.2 | drt_violations best 750342 last 750342 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_2_tapbal_grt | 1.8 | last meaningful line 0.3 h ago (56/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_etile__t4-1524120 | ot_s81_etile__t4 | pregrt_ff_hold | 0.3 | repair_TNS best 12528.8 last 12528.8 rows 209 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_2_route | 11.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (2117/2117 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 5_1_grt | 13.2 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | tt_setup_repair | 4.2 | repair_Violations best 1794 last 1794 rows 55 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1486948-19825 | 1486948 | route | 0.4 | last meaningful line 0.3 h ago (232/232 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1655648-9714 | 1655648 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1841607-29708 | 1841607 | run | 0.1 | last meaningful line 0.0 h ago (24336/24336 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1841608-2330 | 1841608 | short_scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1912922-27841 | 1912922 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1913608-4058 | 1913608 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1914037-30220 | 1914037 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3709108-21585 | 3709108 | generate_abstract | 2.4 | last meaningful line 2.3 h ago (82/82 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | so_1913436_ff_68166 | so_1913436_ff_68166 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1913436_tt_68166 | so_1913436_tt_68166 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | stoic_dubinsky | stoic_dubinsky | 5_2_route | 0.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 8.2 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 13.4 | last meaningful line 0.5 h ago (294/1305 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_2_route | 2.9 | drt_violations best 1060 last 1060 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 14.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 9.3 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 31619 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 12.5 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 18.7 | drt_violations best 119507 last 119507 rows 2 | before-window best 398647, window best 119507 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 14.5 | drt_violations best 51788 last 51788 rows 3 | before-window best 314981, window best 51788 | PROGRESS: drt_violations improved 83.6 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 14.6 | last meaningful line 0.3 h ago (3798/3798 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 18.9 | drt_violations best 35547 last 35547 rows 9 | before-window best 212999, window best 35547 | PROGRESS: drt_violations improved 83.3 % in window |  |
| epyc7 | dpkit-ot_s81_etile__t5-1847 | ot_s81_etile__t5 | tt_setup_repair_grt | 0.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 8.7 | repair_TNS best 9114.02 last 9114.02 rows 5 | before-window best 9576.95, window best 9114.02 | PROGRESS: repair_TNS improved 4.8 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 8.3 | last meaningful line 0.0 h ago (827/827 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 65.9 | drt_violations best 6642 last 6642 rows 6 | before-window best 538865, window best 6642 | PROGRESS: drt_violations improved 98.8 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 17.6 | last meaningful line 0.0 h ago (8136/8136 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 18.8 | last meaningful line 0.0 h ago (2127/2127 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | 5_2_route | 7.7 | drt_violations best 591276 last 591276 rows 1 | before-window best 591276, window best 591276 | PROGRESS: drt_violations: active iteration at 430038 < best completed total 591276 (in-ite |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 10.2 | drt_violations best 54692 last 54692 rows 2 | before-window best 182170, window best 54692 | PROGRESS: drt_violations improved 70.0 % in window |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 10.2 | drt_violations best 10877 last 10877 rows 5 | before-window best 182808, window best 10877 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 14.6 | last meaningful line 0.2 h ago (8096/8096 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 20.7 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 277279 < best completed total 363237 (in-ite |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 9.0 | drt_violations best 1160 last 1160 rows 4 | before-window best 103706, window best 1160 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 8.9 | last meaningful line 0.1 h ago (2665/2665 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 9.3 | repair_TNS best 162625 last 162625 rows 7 | before-window best 167034, window best 162625 | PROGRESS: repair_TNS improved 2.6 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 9.2 | last meaningful line 0.2 h ago (441/441 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 24.8 | drt_violations best 19 last 19 rows 21 | before-window best 142073, window best 19 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | abstract_exact | 14.5 | last meaningful line 0.2 h ago (7/7 lines) | PROGRESS: log still growing |  |

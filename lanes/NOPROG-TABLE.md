# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 141, 'NO-DATA': 20, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 18, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 19.6 | last meaningful line 18.5 h ago (56/519 lines) | NO-PROGRESS: no new non-iteration log line for 18.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.9 | last meaningful line 8.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 5.1 | last meaningful line 4.5 h ago (156/205 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 5.1 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 12.0 | last meaningful line 10.0 h ago (56/468 lines) | NO-PROGRESS: no new non-iteration log line for 10.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 4.5 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 16.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 5.5 | grt rounds 4 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 5.3 | grt rounds 2 overflow 5:21555 -> 10:9114 | GRT-LABEL: DESIGN-FAIL: overflow 9114 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 4.8 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 4.1 | grt rounds 3 overflow 5:15310 -> 10:6917 -> 15:5716 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 3.6 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 4.3 | grt rounds 8 overflow 15:1848 -> 20:1795 -> 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 5.2 | grt rounds 8 overflow 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 10.6 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 13.0 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 13.6 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 4.8 | grt rounds 3 overflow 5:96391 -> 10:7751 -> 15:5833 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 4.6 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t12_2 | codex2-headdie-route-t12_2 | drt | 3.2 | last meaningful line 0.1 h ago (1233/1233 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_2 | codex2-headdie-route-t13_2 | drt | 2.0 | last meaningful line 0.0 h ago (1128/1128 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_26 | codex2-headdie-route-t13_26 | drt | 2.1 | last meaningful line 0.0 h ago (1305/1305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_25 | codex2-headdie-route-t14_25 | drt | 1.0 | last meaningful line 0.0 h ago (942/942 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_26 | codex2-headdie-route-t14_26 | drt | 1.0 | last meaningful line 0.0 h ago (778/778 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_15 | codex2-headdie-route-t15_15 | drt | 0.3 | last meaningful line 0.0 h ago (358/358 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_19 | codex2-headdie-route-t15_19 | drt | 0.0 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_2 | codex2-headdie-route-t15_2 | drt | 0.4 | last meaningful line 0.0 h ago (302/302 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_25 | codex2-headdie-route-t15_25 | drt | 1.1 | last meaningful line 0.0 h ago (856/856 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_6 | codex2-headdie-route-t15_6 | drt | 0.2 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_15 | codex2-headdie-route-t16_15 | drt | 0.5 | last meaningful line 0.0 h ago (1052/1052 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_19 | codex2-headdie-route-t16_19 | drt | 0.1 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 6.4 | last meaningful line 1.3 h ago (272/1279 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 1.6 | overflow best 0.2982 last 0.5069 rows 227 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1539899 | sle_hc0 | 3_3_place_gp | 0.8 | overflow best 0.21 last 0.21 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1423517 | sle_hc0 | 3_3_place_gp | 0.9 | overflow best 0.1931 last 0.1931 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1025516 | sle_hc0 | 3_5_place_dp | 1.3 | last meaningful line -0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1561669 | sle_hc2 | 3_3_place_gp | 0.8 | overflow best 0.0998 last 0.0998 rows 50 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1182331 | sle_hc2 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-2347774 | sle_sc_v1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-2167116 | slw_su_l1 | 3_3_place_gp | 0.3 | overflow best 0.1417 last 0.1417 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1974226 | slw_su_l1 | postplace_setup | 0.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (11936/11936 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 9.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | frosty_wing | frosty_wing | fresh | 4.4 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | funny_mccarthy | funny_mccarthy | generate_abstract | 4.7 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 5.3 | drt_violations best 102998 last 102998 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 4.2 | last meaningful line 3.3 h ago (1269/1269 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 3.6 | last meaningful line 3.3 h ago (1269/1269 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | recursing_antonelli | recursing_antonelli | routed-shorts | 3.9 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2937435_pg_15348 | so_2937435_pg_15348 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 5.5 | last meaningful line 0.1 h ago (293/294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 14.9 | drt_violations best 50399 last 50399 rows 5 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc13 | otc-3541694-25924 | 3541694 | 5_2_route | 2.0 | drt_violations best 5478 last 5478 rows 9 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-356920-24508 | 356920 | 6_1_merge | 0.9 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-570428-26434 | 570428 | deck_pin | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-593266-16694 | 593266 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-838237-16167 | 838237 | parent_only_0 | 0.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_4070629_pg_85771 | so_4070629_pg_85771 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | so_560942_pg_71818 | so_560942_pg_71818 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_830284_ff_53794 | so_830284_ff_53794 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | so_830284_tt_53794 | so_830284_tt_53794 | signoff | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | codex2-headdie-route-t15_7 | codex2-headdie-route-t15_7 | drt | 0.6 | last meaningful line 0.0 h ago (1176/1176 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t16_4 | codex2-headdie-route-t16_4 | drt | 0.2 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t16_8 | codex2-headdie-route-t16_8 | drt | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t17_11 | codex2-headdie-route-t17_11 | drt | 0.0 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 10.7 | repair_Violations best 3306 last 3306 rows 49 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_ctl_n-2784812 | hd_ctl_n | 6_1_fill | 4.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 4.0 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | tt_setup_repair | 14.9 | repair_TNS best 13428.3 last 13428.3 rows 623 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | 6_report | 11.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | postcts_gate_FF | 10.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | 5_2_route | 3.0 | drt_violations best 3492 last 3492 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t25-2561092 | slice_station__t25 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5161/5161 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (669/669 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | tt_setup_repair_grt | 1.8 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | postcts_gate_TT | 2.9 | last meaningful line -0.0 h ago (1837/1837 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (247/248 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 3.0 | last meaningful line 0.2 h ago (255/256 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (516/569 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t48-2805053 | slice_station__t48 | 6_report | 2.9 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-2599513-1-seed.drc | ot-rb-2599513-1-seed.drc | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 4.7 | repair_TNS best 20767.7 last 20767.7 rows 3 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 4.6 | drt_violations best 87795 last 87795 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 4.3 | drt_violations best 216361 last 216361 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 4.3 | last meaningful line 0.2 h ago (278/278 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 3.7 | last meaningful line 0.2 h ago (279/279 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 9.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-3056957 | cbf_q00 | 3_3_place_gp | 0.7 | overflow best 0.3384 last 0.3384 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbf_q00__cl870de686-1555968 | cbf_q00 | 3_3_place_gp | 1.3 | overflow best 0.0999 last 0.0999 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2910692 | cbn_q01 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.2472 last 0.2472 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-2910682 | cbn_q01 | 3_3_place_gp | 0.8 | overflow best 0.4765 last 0.4765 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | tt_setup_repair | 2.2 | repair_Violations best 560 last 560 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1841055 | cbn_q11 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (1844/1876 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 13.6 | last meaningful line 0.1 h ago (7462/7462 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.0 | last meaningful line 0.3 h ago (11245/11245 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (428/428 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 4.2 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (300/1310 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | tt_setup_repair | 4.3 | repair_TNS best 7.267 last 7.267 rows 227 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | pregrt_ff_hold | 3.6 | repair_TNS best 318590 last 318590 rows 92 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5056/5056 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8 last 0.8135 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-3144858 | sle_hc0 | 3_3_place_gp | 0.7 | overflow best 0.2695 last 0.2695 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv4242de79-410878 | sle_st_a_v2 | 2_1_floorplan | 0.1 | repair_Viol best 2348 last 2348 rows 514 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-134627 | sle_stm_v1 | reg_fanout | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | tt_setup_repair_grt | 2.4 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (1635/1667 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (4850/4850 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | postcts_gate_TT | 2.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (575/581 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_2_route | 1.9 | last meaningful line 0.1 h ago (229/230 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2258494 | slw_hc2 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2278248-0-digest | ot-rb-2278248-0-digest | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 3.7 | last meaningful line 0.2 h ago (320/320 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 19.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_1_grt | 5.2 | last meaningful line 0.4 h ago (233/233 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | otc-624977-27689 | 624977 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | vigorous_noyce | vigorous_noyce | 6_report | 2.0 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 6.2 | last meaningful line 0.5 h ago (1292/1293 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 6.2 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | postcts_gate_FF | 15.2 | last meaningful line 0.3 h ago (2781/2781 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 10.6 | last meaningful line 0.1 h ago (159/159 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | pregrt_ff_hold | 4.9 | repair_Violations best 2252 last 2252 rows 129 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 16.7 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (6554/6554 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 7.2 | last meaningful line 0.1 h ago (1750/1750 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 5.0 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | pregrt_ff_hold | 5.4 | repair_TNS best 12036.4 last 12036.4 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | tt_setup_repair_grt | 10.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_2_route | 9.8 | drt_violations best 12247 last 12247 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 10.7 | last meaningful line 0.2 h ago (2515/2565 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 3.0 | last meaningful line 3.0 h ago (2/2 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | 5_1_grt | 4.9 | grt_hold_TNS best 25284.2 last 25284.2 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 5.3 | repair_TNS best 203528 last 203528 rows 8 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-1539853-4955 | 1539853 | macros_only_2 | 0.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 5.3 | last meaningful line 0.9 h ago (326/326 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-1923373-17932 | 1923373 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1925592-4556 | 1925592 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 4.2 | last meaningful line 0.3 h ago (324/325 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-3048103-21932 | 3048103 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (298/299 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | 5_2_route | 5.2 | last meaningful line 0.5 h ago (300/301 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 5.6 | drt_violations best 22500 last 22500 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 5.5 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 5.5 | last meaningful line 0.2 h ago (323/323 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 5.0 | last meaningful line 0.2 h ago (2535/2535 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 8.2 | drt_violations best 34875 last 34875 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_2_route | 8.4 | drt_violations best 4676 last 4676 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 6.4 | last meaningful line 0.2 h ago (274/275 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | 5_2_route | 3.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | 5_2_route | 3.6 | drt_violations best 7562 last 7562 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | postcts_gate_TT | 3.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-2911994 | slice_station__t23 | 5_2_route | 3.3 | drt_violations best 3662 last 3662 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | 5_2_route | 3.3 | last meaningful line 0.1 h ago (259/260 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 5_2_route | 3.4 | drt_violations best 7813 last 7813 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (266/267 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | 5_1_grt | 3.7 | last meaningful line 0.1 h ago (1736/1767 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t7__cl362204c4-2916021 | slice_station__t7 | abstract_exact | 3.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 9.4 | last meaningful line 0.5 h ago (12821/12821 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | otc-3585348-21684 | 3585348 | merged_27 | 2.8 | last meaningful line 0.0 h ago (791/791 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_40491_pg_9041 | so_40491_pg_9041 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 28.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 10.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 10.0 | drt_violations best 2398 last 2398 rows 15 | before-window best 40428, window best 2398 | PROGRESS: drt_violations improved 94.1 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 8.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 14.7 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 297831 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 10.5 | drt_violations best 77351 last 77351 rows 2 | before-window best 314981, window best 77351 | PROGRESS: drt_violations improved 75.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 10.6 | last meaningful line 0.2 h ago (3614/3614 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 18.9 | drt_violations best 302204 last 302204 rows 6 | before-window best 328226, window best 302204 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 18.6 | drt_violations best 401521 last 401521 rows 2 | before-window best 626172, window best 401521 | PROGRESS: drt_violations improved 35.9 % in window |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 9.4 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | tt_setup_repair | 1.8 | repair_Violations best 0 last 0 rows 31 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 61.9 | drt_violations best 156703 last 156703 rows 2 | before-window best 538865, window best 156703 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 4_2_tapbal_grt | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 5_1_grt | 2.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 7.0 | last meaningful line 0.1 h ago (5732/5732 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 14.8 | last meaningful line 0.1 h ago (1886/1886 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 9.2 | last meaningful line 0.5 h ago (16364/16364 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1035222-403 | 1035222 | 4_1_cts | 4.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 20.8 | drt_violations best 30579 last 30579 rows 2 | before-window best 142073, window best 30579 | PROGRESS: drt_violations improved 78.5 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 10.5 | drt_violations best 12971 last 12971 rows 3 | before-window best 117649, window best 12971 | PROGRESS: drt_violations improved 89.0 % in window |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 10.6 | drt_violations best 1 last 1 rows 47 | before-window best 153760, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

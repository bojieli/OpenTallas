# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 22:47 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 2, 'GRT-LABEL': 15, 'YOUNG': 136, 'NO-DATA': 19, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 21, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 18.6 | last meaningful line 17.5 h ago (56/505 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.9 | last meaningful line 7.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 4.1 | last meaningful line 3.5 h ago (156/201 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 4.1 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 11.0 | last meaningful line 9.0 h ago (56/464 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 5_1_grt | 15.3 | grt rounds 2 overflow 5:61943 -> 10:63067 | UNSIGNABLE: GRT overflow flat: overflow 61943 at iteration 5 -> 63067 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | eco2-base-291400 | eco2-base | signoff | 6.5 | last meaningful line 6.5 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | CANCELLED |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 3.5 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 15.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 4.5 | grt rounds 3 overflow 5:22647 -> 10:9041 -> 15:7362 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 3.8 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:15310 -> 10:6917 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:9524 -> 10:7589 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 3.3 | grt rounds 7 overflow 10:1979 -> 15:1848 -> 20:1795 -> 25:2272 -> 30:1811 -> 35:1719 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 4.2 | grt rounds 7 overflow 10:3338 -> 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 9.6 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 12.0 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 12.6 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 9.7 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:96391 -> 10:7751 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:92906 -> 10:7546 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t12_2 | codex2-headdie-route-t12_2 | drt | 2.2 | last meaningful line 0.1 h ago (857/857 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_1 | codex2-headdie-route-t13_1 | drt | 1.3 | last meaningful line 0.0 h ago (1265/1265 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_2 | codex2-headdie-route-t13_2 | drt | 1.0 | last meaningful line 0.0 h ago (639/639 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_26 | codex2-headdie-route-t13_26 | drt | 1.1 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_27 | codex2-headdie-route-t13_27 | drt | 0.8 | last meaningful line 0.0 h ago (734/734 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_14 | codex2-headdie-route-t14_14 | shorts | 0.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_15 | codex2-headdie-route-t14_15 | drt | 0.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_18 | codex2-headdie-route-t14_18 | drt | 0.2 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_19 | codex2-headdie-route-t14_19 | drt | 0.2 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_14 | codex2-headdie-route-t15_14 | drt | 0.3 | last meaningful line 0.0 h ago (976/976 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_18 | codex2-headdie-route-t15_18 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_25 | codex2-headdie-route-t15_25 | drt | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 5.4 | last meaningful line 0.3 h ago (272/1276 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cld7bf7197-873681 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.1913 last 0.1918 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 0.6 | overflow best 0.5593 last 0.5607 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1025516 | sle_hc0 | 2_1_floorplan | 0.3 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1182331 | sle_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (11873/11873 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 8.5 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | frosty_wing | frosty_wing | admission | 3.4 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | funny_mccarthy | funny_mccarthy | routed-shorts | 3.7 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-2937435-2-final.drc | ot-rb-2937435-2-final.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 4.3 | last meaningful line 0.8 h ago (292/293 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | otc-2384387-16234 | 2384387 | run | 3.3 | last meaningful line 2.3 h ago (1269/1269 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 3.2 | last meaningful line 2.3 h ago (1269/1269 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 2.6 | last meaningful line 2.3 h ago (1269/1269 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | recursing_antonelli | recursing_antonelli | admission | 2.9 | last meaningful line 0.1 h ago (319/319 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | so_4182701_pg_42769 | so_4182701_pg_42769 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | abstract_exact | 18.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | generate_abstract | 19.3 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | postcts_gate_TT | 15.8 | last meaningful line 0.1 h ago (824/824 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1621737-31546 | 1621737 | 5_2_route | 3.1 | drt_violations best 9667 last 9667 rows 3 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 13.9 | drt_violations best 158189 last 158189 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | otc-3541694-25924 | 3541694 | chain-launch | 1.0 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3818232-16481 | 3818232 | merged_3 | 0.7 | last meaningful line 0.0 h ago (689/689 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-4032447-23874 | 4032447 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-4135469-10191 | 4135469 | merged_8 | 0.3 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-8721-17790 | 8721 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_281637_ff_44572 | so_281637_ff_44572 | signoff3 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_281637_tt_44572 | so_281637_tt_44572 | signoff3 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | so_3643534_pg_49519 | so_3643534_pg_49519 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_4070629_ff_85771 | so_4070629_ff_85771 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | so_4070629_tt_85771 | so_4070629_tt_85771 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | codex2-headdie-route-t12_1 | codex2-headdie-route-t12_1 | drt | 2.9 | last meaningful line 0.1 h ago (1176/1176 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t13_25 | codex2-headdie-route-t13_25 | drt | 1.3 | last meaningful line 0.0 h ago (1437/1437 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t14_27 | codex2-headdie-route-t14_27 | drt | 0.9 | last meaningful line 0.0 h ago (935/935 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t14_6 | codex2-headdie-route-t14_6 | drt | 0.1 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | sdc_lint | 3.3 | last meaningful line 3.3 h ago (1/1 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 9.7 | repair_TNS best 143750 last 143750 rows 65 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-hd_ctl_n-2784812 | hd_ctl_n | 5_2_route | 3.2 | drt_violations best 10554 last 10554 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 3.0 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (218/219 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t25-2561092 | slice_station__t25 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (2984/2984 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (1563/1595 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | tt_setup_measure_grt | 0.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (2196/2196 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3733/3733 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t46-1815828 | slice_station__t46 | 6_report | 2.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t48-2805053 | slice_station__t48 | 5_2_route | 1.9 | drt_violations best 9723 last 9723 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | ot-rb-2599513-0-digest | ot-rb-2599513-0-digest | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 3.7 | last meaningful line 0.1 h ago (2383/2383 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 3.3 | last meaningful line 0.4 h ago (302/303 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 3.3 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 3.1 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | readback | 2.7 | last meaningful line 1.8 h ago (11003/11003 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 8.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 8.4 | drt_violations best 26926 last 26926 rows 2 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl870de686-1555968 | cbf_q00 | 2_3_floorplan_tapcell | 0.3 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2286636 | cbn_q00 | synth_odb_v | 0.1 | last meaningful line -0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (7675/7675 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1841055 | cbn_q11 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4698/4698 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1761376 | cbx_q10 | 3_3_place_gp | 0.3 | last meaningful line -0.0 h ago (154/154 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1664371 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.3528 last 0.405 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 12.6 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (11213/11213 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (4558/4559 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (389/389 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 3.2 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 1.6 | last meaningful line 0.3 h ago (300/1304 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (6565/6565 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | 4_1_cts | 2.6 | repair_Viol best 946 last 946 rows 260 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-2198208 | sle_su_l1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4706/4706 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | 5_1_grt | 1.6 | last meaningful line 0.1 h ago (573/599 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4780/4780 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (4245/4245 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | tt_setup_repair | 0.8 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2258494 | slw_hc2 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (288/288 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (5521/5521 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-888516 | slw_hc3 | 3_3_place_gp | 0.6 | overflow best 0.1936 last 0.1936 rows 48 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2278248-0-digest | ot-rb-2278248-0-digest | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-1059452-15734 | 1059452 | run | 2.4 | last meaningful line 2.3 h ago (238/238 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 2.7 | last meaningful line 0.2 h ago (316/316 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 18.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_1_grt | 4.2 | last meaningful line 0.4 h ago (229/229 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | recursing_wozniak | recursing_wozniak | 6_report | 1.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | vigorous_noyce | vigorous_noyce | 5_2_route | 1.0 | drt_violations best 19311 last 19311 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 5.2 | last meaningful line 0.5 h ago (1286/1287 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 5.2 | last meaningful line 0.5 h ago (1296/1297 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | postcts_gate_FF | 14.2 | last meaningful line 0.2 h ago (1050/1050 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 9.6 | last meaningful line 0.1 h ago (96/96 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | tt_setup_repair | 3.9 | repair_Violations best 4817 last 4866 rows 137 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 15.7 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (6444/6444 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 6.2 | last meaningful line 0.2 h ago (1740/1740 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 4.0 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_2_route | 8.8 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 9.7 | last meaningful line 0.5 h ago (1340/2470 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 2.0 | last meaningful line 2.0 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | eco2-eco622-720366 | eco2-eco622 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1013242-1038 | 1013242 | 5_1_grt | 3.9 | grt_hold_TNS best 29961 last 29961 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-1132782-312 | 1132782 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 4.3 | repair_TNS best 215536 last 215536 rows 3 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 4.3 | last meaningful line 0.4 h ago (324/324 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 3.2 | last meaningful line 0.7 h ago (318/319 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-3048103-21932 | 3048103 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (290/291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 4.2 | last meaningful line 0.1 h ago (376/376 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 4.6 | drt_violations best 117956 last 117956 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_1_grt | 4.5 | last meaningful line 4.3 h ago (202/334 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 4.5 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 4.0 | repair_TNS best 783.984 last 783.984 rows 16 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 7.2 | drt_violations best 34875 last 34875 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_2_route | 7.4 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 5.4 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t17-2525816 | slice_station__t17 | abstract_exact | 2.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (236/237 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | hat_gate_before_FF | 2.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-2911994 | slice_station__t23 | 5_2_route | 2.3 | last meaningful line 0.2 h ago (231/232 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | postcts_gate_FF | 2.3 | last meaningful line 0.0 h ago (606/606 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (251/252 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (24415/24415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | hat_gate_before_TT | 2.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t7__cl362204c4-2916021 | slice_station__t7 | 5_2_route | 2.3 | drt_violations best 4348 last 4348 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | hat_gate_after_TT | 2.7 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 8.4 | last meaningful line 0.1 h ago (12794/12794 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | otc-3585348-21684 | 3585348 | macros_only_26 | 1.8 | last meaningful line 0.0 h ago (812/812 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 27.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 9.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 9.0 | drt_violations best 2448 last 2448 rows 14 | before-window best 167074, window best 2448 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 7.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 13.7 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 321297 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 9.5 | drt_violations best 314981 last 314981 rows 1 | before-window best 314981, window best 314981 | PROGRESS: drt_violations: active iteration at 128221 < best completed total 314981 (in-ite |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 9.6 | last meaningful line 0.1 h ago (3334/3334 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 13.9 | last meaningful line 0.0 h ago (11709/11709 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 10.1 | drt_violations best 4 last 4 rows 48 | before-window best 61656, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 17.9 | drt_violations best 302204 last 302204 rows 6 | before-window best 328226, window best 302204 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 17.6 | drt_violations best 401521 last 401521 rows 2 | before-window best 626172, window best 401521 | PROGRESS: drt_violations improved 35.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | 5_1_grt | 9.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 60.9 | drt_violations best 538865 last 538865 rows 1 | before-window best 538865, window best 538865 | PROGRESS: drt_violations: active iteration at 242629 < best completed total 538865 (in-ite |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 13.8 | last meaningful line 0.1 h ago (1828/1828 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 4_1_cts | 4.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 8.2 | last meaningful line 0.3 h ago (16251/16251 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1035222-403 | 1035222 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 19.8 | drt_violations best 142073 last 142073 rows 1 | before-window best 142073, window best 142073 | PROGRESS: drt_violations: active iteration at 34880 < best completed total 142073 (in-iter |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 9.5 | drt_violations best 19430 last 19430 rows 2 | before-window best 117649, window best 19430 | PROGRESS: drt_violations improved 83.5 % in window |  |
| intel2 | dpkit-slice_station__t12-2909707 | slice_station__t12 | 5_2_route | 2.3 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | 5_1_grt | 2.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 12.1 | last meaningful line 0.0 h ago (3949/3949 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 9.6 | drt_violations best 1 last 1 rows 47 | before-window best 153760, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

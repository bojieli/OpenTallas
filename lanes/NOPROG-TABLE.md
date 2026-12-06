# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 138, 'NO-DATA': 22, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 16, 'END-EARLY': 2}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 19.1 | last meaningful line 18.0 h ago (56/505 lines) | NO-PROGRESS: no new non-iteration log line for 18.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.4 | last meaningful line 8.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 8.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 4.6 | last meaningful line 4.0 h ago (156/203 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 4.6 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 11.5 | last meaningful line 9.5 h ago (56/467 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 4.0 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 16.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 5.0 | grt rounds 4 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 4.3 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:15310 -> 10:6917 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:9524 -> 10:7589 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 3.8 | grt rounds 8 overflow 15:1848 -> 20:1795 -> 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 4.7 | grt rounds 7 overflow 10:3338 -> 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 10.1 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 12.5 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 13.1 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 10.2 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 4.3 | grt rounds 3 overflow 5:96391 -> 10:7751 -> 15:5833 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 4.1 | grt rounds 2 overflow 5:92906 -> 10:7546 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t12_2 | codex2-headdie-route-t12_2 | drt | 2.7 | last meaningful line 0.1 h ago (964/964 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_2 | codex2-headdie-route-t13_2 | drt | 1.5 | last meaningful line 0.0 h ago (852/852 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_26 | codex2-headdie-route-t13_26 | drt | 1.6 | last meaningful line 0.0 h ago (1027/1027 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_27 | codex2-headdie-route-t13_27 | drt | 1.3 | last meaningful line 0.0 h ago (1209/1209 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_25 | codex2-headdie-route-t14_25 | drt | 0.5 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_26 | codex2-headdie-route-t14_26 | drt | 0.5 | last meaningful line 0.0 h ago (436/436 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_8 | codex2-headdie-route-t14_8 | drt | 0.2 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_12 | codex2-headdie-route-t15_12 | drt | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_16 | codex2-headdie-route-t15_16 | drt | 0.1 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_25 | codex2-headdie-route-t15_25 | drt | 0.6 | last meaningful line 0.0 h ago (529/529 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_4 | codex2-headdie-route-t15_4 | drt | 0.5 | last meaningful line 0.0 h ago (961/961 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_8 | codex2-headdie-route-t15_8 | fresh | 0.3 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 5.9 | last meaningful line 0.8 h ago (272/1278 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cld7bf7197-873681 | cbn_q00 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 1.1 | overflow best 0.3022 last 0.4778 rows 107 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1539899 | sle_hc0 | 2_2_floorplan_macro | 0.3 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1423517 | sle_hc0 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1025516 | sle_hc0 | 3_3_place_gp | 0.8 | overflow best 0.6696 last 0.6696 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1561669 | sle_hc2 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1182331 | sle_hc2 | 3_3_place_gp | 0.6 | overflow best 0.6553 last 0.6553 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (11909/11909 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 9.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | frosty_wing | frosty_wing | 6_report | 3.9 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | funny_mccarthy | funny_mccarthy | fresh | 4.2 | last meaningful line 0.1 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2937435-2-final.drc | ot-rb-2937435-2-final.drc | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 4.8 | last meaningful line 0.8 h ago (294/295 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | otc-1908444-9375 | 1908444 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1908833-27345 | 1908833 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 3.7 | last meaningful line 2.8 h ago (1269/1269 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 3.1 | last meaningful line 2.8 h ago (1269/1269 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | recursing_antonelli | recursing_antonelli | 5_2_route | 3.4 | drt_violations best 1790 last 1790 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | so_4182701_pg_42769 | so_4182701_pg_42769 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | abstract_exact | 19.8 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 14.4 | drt_violations best 64093 last 64093 rows 4 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | otc-3541694-25924 | 3541694 | chain-launch | 1.5 | last meaningful line 0.0 h ago (605/605 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-356920-24508 | 356920 | 5_2_route | 0.4 | drt_violations best 11754 last 11754 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | otc-570428-26434 | 570428 | deck_pin | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-592346-9101 | 592346 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-593266-16694 | 593266 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (282/1295 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | so_4070629_pg_85771 | so_4070629_pg_85771 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_560942_ff_71818 | so_560942_ff_71818 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | so_560942_tt_71818 | so_560942_tt_71818 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | codex2-headdie-route-t14_27 | codex2-headdie-route-t14_27 | drt | 1.4 | last meaningful line 0.0 h ago (1365/1365 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t15_3 | codex2-headdie-route-t15_3 | drt | 0.2 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t15_7 | codex2-headdie-route-t15_7 | drt | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t16_10 | codex2-headdie-route-t16_10 | drt | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 10.2 | repair_Viol best 571 last 571 rows 61 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-hd_ctl_n-2784812 | hd_ctl_n | 5_2_route | 3.7 | drt_violations best 10554 last 10554 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 3.5 | last meaningful line 0.3 h ago (260/261 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | tt_setup_repair | 14.4 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | postcts_gate_FF | 9.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (228/229 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t25-2561092 | slice_station__t25 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5062/5062 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | 5_1_grt | 1.3 | last meaningful line 0.1 h ago (279/453 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (254/1258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | postcts_gate_FF | 1.3 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (249/250 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (1661/1667 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4027/4027 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t48-2805053 | slice_station__t48 | 5_2_route | 2.4 | drt_violations best 9723 last 9723 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | ot-rb-2599513-1-seed.drc | ot-rb-2599513-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 4.2 | repair_TNS best 22176.3 last 22176.3 rows 8 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 4.1 | drt_violations best 87795 last 87795 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 3.8 | drt_violations best 216361 last 216361 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 3.8 | last meaningful line 0.1 h ago (276/276 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 3.6 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 3.2 | last meaningful line 0.2 h ago (277/277 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 9.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3042451_pg_70100 | so_3042451_pg_70100 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 8.9 | drt_violations best 16048 last 16048 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-3056957 | cbf_q00 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl870de686-1555968 | cbf_q00 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2286636 | cbn_q00 | 3_3_place_gp | 0.6 | overflow best 0.1934 last 0.1934 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2910692 | cbn_q01 | 2_1_floorplan | 0.3 | repair_Viol best 5868 last 5868 rows 1247 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-2910682 | cbn_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9246 last 0.9246 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (8068/8068 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1841055 | cbn_q11 | 3_3_place_gp | 0.7 | overflow best 0.3731 last 0.3731 rows 22 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | tt_setup_repair | 1.3 | repair_TNS best 296895 last 296895 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1761376 | cbx_q10 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1664371 | cbx_q10 | postplace_setup | 0.8 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 2.1 | repair_Remaining best 152458 last 152458 rows 42 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 13.1 | last meaningful line 0.2 h ago (7012/7012 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.5 | last meaningful line 0.2 h ago (11219/11219 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (58/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 3.7 | last meaningful line 0.1 h ago (434/434 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.8 h ago (300/1307 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | tt_setup_repair | 3.8 | repair_TNS best 1827.21 last 1827.21 rows 58 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (7387/7387 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (4799/4800 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1432/1432 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-3144858 | sle_hc0 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-2198208 | sle_su_l1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (1555/1555 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (4782/4782 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | 5_1_grt | 1.3 | repair_Remaining best 58388 last 58388 rows 69 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | postcts_gate_FF | 1.4 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2258494 | slw_hc2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2278248-0-digest | ot-rb-2278248-0-digest | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1059452-15734 | 1059452 | run | 2.9 | last meaningful line 2.8 h ago (238/238 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 3.2 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 18.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_1_grt | 4.7 | last meaningful line 0.4 h ago (231/231 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | vigorous_noyce | vigorous_noyce | 5_2_route | 1.5 | drt_violations best 19311 last 19311 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 5.7 | last meaningful line 0.3 h ago (1290/1291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 5.7 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | postcts_gate_FF | 14.7 | last meaningful line 0.1 h ago (2775/2775 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 10.1 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | pregrt_ff_hold | 4.4 | repair_Violations best 4205 last 4299 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 16.2 | last meaningful line 0.8 h ago (280/281 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 3.3 | last meaningful line 0.2 h ago (6480/6480 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 6.7 | last meaningful line 0.2 h ago (1745/1745 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 4.5 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | tt_setup_repair | 4.9 | repair_TNS best 3171.76 last 3171.76 rows 163 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_2_route | 9.3 | drt_violations best 16967 last 16967 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 10.2 | last meaningful line 0.1 h ago (2491/2491 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 2.5 | last meaningful line 2.5 h ago (2/2 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 4.4 | repair_TNS best 28495.7 last 28495.7 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 4.8 | grt_hold_TNS best 209780 last 209780 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1539853-4955 | 1539853 | parent | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 4.8 | last meaningful line 0.4 h ago (326/326 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 3.7 | last meaningful line 0.8 h ago (320/321 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3048103-21932 | 3048103 | 5_2_route | 3.0 | last meaningful line 0.3 h ago (294/295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | 5_2_route | 4.7 | last meaningful line 0.1 h ago (298/299 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 5.1 | drt_violations best 117956 last 117956 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 5.0 | last meaningful line -0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 5.0 | last meaningful line 0.2 h ago (321/321 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 4.5 | repair_TNS best 425.958 last 425.958 rows 6 | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 7.7 | drt_violations best 34875 last 34875 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_2_route | 7.9 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 5.9 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t12-2909707 | slice_station__t12 | abstract_exact | 2.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | postcts_gate_FF | 2.8 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | 5_2_route | 3.1 | drt_violations best 7562 last 7562 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-2911994 | slice_station__t23 | 5_2_route | 2.8 | drt_violations best 3662 last 3662 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (250/250 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 5_2_route | 2.9 | last meaningful line 0.2 h ago (259/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (258/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | postcts_gate_FF | 3.2 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 8.9 | last meaningful line 0.0 h ago (12821/12821 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | otc-3585348-21684 | 3585348 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | so_40491_pg_9041 | so_40491_pg_9041 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 28.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 9.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 9.5 | drt_violations best 2398 last 2398 rows 15 | before-window best 167074, window best 2398 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 8.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 14.2 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 297831 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 10.0 | drt_violations best 314981 last 314981 rows 1 | before-window best 314981, window best 314981 | PROGRESS: drt_violations: active iteration at 108349 < best completed total 314981 (in-ite |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 10.1 | last meaningful line 0.1 h ago (3440/3440 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 18.4 | drt_violations best 302204 last 302204 rows 6 | before-window best 328226, window best 302204 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 18.1 | drt_violations best 401521 last 401521 rows 2 | before-window best 626172, window best 401521 | PROGRESS: drt_violations improved 35.9 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 61.4 | drt_violations best 538865 last 538865 rows 1 | before-window best 538865, window best 538865 | PROGRESS: drt_violations: active iteration at 213946 < best completed total 538865 (in-ite |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | tt_setup_repair | 1.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 6.5 | last meaningful line 0.0 h ago (5683/5683 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 14.3 | last meaningful line 0.1 h ago (1836/1836 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 8.7 | last meaningful line 0.1 h ago (16364/16364 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1035222-403 | 1035222 | 4_1_cts | 4.4 | repair_Violations best 0 last 0 rows 33 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 20.3 | drt_violations best 30579 last 30579 rows 2 | before-window best 142073, window best 30579 | PROGRESS: drt_violations improved 78.5 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 10.0 | drt_violations best 19430 last 19430 rows 2 | before-window best 117649, window best 19430 | PROGRESS: drt_violations improved 83.5 % in window |  |
| intel2 | dpkit-slice_station__t7__cl362204c4-2916021 | slice_station__t7 | 5_2_route | 2.8 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 10.6 | drt_violations best 4 last 4 rows 48 | before-window best 61656, window best 4 | END-EARLY: flat low plateau at 4 violations: route ends after the running iteration, ECO ne |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 10.1 | drt_violations best 1 last 1 rows 47 | before-window best 153760, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

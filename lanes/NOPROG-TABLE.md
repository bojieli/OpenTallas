# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 16, 'YOUNG': 124, 'NO-DATA': 29, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 24, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 20.8 | last meaningful line 19.8 h ago (56/523 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 6.5 | grt rounds 9 overflow 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:3517 -> 40:3646 -> 45:3620; best 3620 | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.2 | last meaningful line 9.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.8 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 6.3 | last meaningful line 5.8 h ago (156/210 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 6.3 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 13.2 | last meaningful line 11.3 h ago (56/471 lines) | NO-PROGRESS: no new non-iteration log line for 11.3 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 7.7 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 5.8 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 17.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 6.5 | grt rounds 4 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:21555 -> 10:9114 | GRT-LABEL: DESIGN-FAIL: overflow 9114 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 6.0 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 5.3 | grt rounds 3 overflow 5:15310 -> 10:6917 -> 15:5716 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 4.8 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 5.5 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 3.8 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 11.8 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 14.2 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 14.8 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 11.9 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 6.1 | grt rounds 3 overflow 5:96391 -> 10:7751 -> 15:5833 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 5.9 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 1.0 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 0.5 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_20 | codex2-headdie-route-t16_20 | drt | 0.2 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_24 | codex2-headdie-route-t16_24 | drt | 0.1 | last meaningful line -0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_27 | codex2-headdie-route-t16_27 | drt | 0.5 | last meaningful line 0.0 h ago (571/571 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_3 | codex2-headdie-route-t16_3 | drt | 0.1 | last meaningful line -0.0 h ago (288/288 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 0.3 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_13 | codex2-headdie-route-t17_13 | drt | 0.0 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_2 | codex2-headdie-route-t17_2 | drt | 0.6 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_3 | codex2-headdie-route-t17_3 | drt | 0.5 | last meaningful line 0.0 h ago (656/656 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_10 | codex2-headdie-route-t18_10 | drt | 0.2 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_14 | codex2-headdie-route-t18_14 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_bftile__t1-3805736 | ot_s81_bftile__t1 | 3_3_place_gp | 0.1 | overflow best 0.6984 last 0.6984 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2__t1-3586059 | ot_s81_spine_h10r2__t1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 2.8 | overflow best 0.2982 last 0.4548 rows 540 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3750247 | sle_fw_v1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3499551 | sle_fw_v2 | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-2347774 | sle_sc_v1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3595364 | sle_st_a_v2 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3199156 | slw_st_b_v1 | synth_odb_v | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_3_place_gp | 1.6 | overflow best 0.2395 last 0.2395 rows 39 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_3_place_gp | 1.7 | overflow best 0.1992 last 0.1992 rows 42 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5432/5432 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (5705/5705 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (12031/12031 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 1.4 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 2.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 5.4 | last meaningful line 4.5 h ago (1269/1269 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 4.8 | last meaningful line 4.5 h ago (1269/1269 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | otc-3858314-18582 | 3858314 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3864290-31675 | 3864290 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3900101-712 | 3900101 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3921602-30746 | 3921602 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3941981-19201 | 3941981 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3942207-10641 | 3942207 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3942268-11112 | 3942268 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4004739-8401 | 4004739 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4050574-24693 | 4050574 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4060216-30808 | 4060216 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4088474-11450 | 4088474 | fresh | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-4089558-21129 | 4089558 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 6.5 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1625657-18693 | 1625657 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3541694-25924 | 3541694 | 5_2_route | 3.0 | drt_violations best 3358 last 3358 rows 12 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | so_830284_pg_53794 | so_830284_pg_53794 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | codex2-headdie-route-t19_12 | codex2-headdie-route-t19_12 | fresh | 0.3 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_23 | codex2-headdie-route-t19_23 | drt | 0.2 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_3 | codex2-headdie-route-t19_3 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | selrange | 2.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 11.9 | repair_TNS best 9871.49 last 9871.49 rows 332 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 5.2 | drt_violations best 11888 last 11888 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 3_1_place_gp_skip_io | 0.0 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | pregrt_ff_hold | 16.1 | repair_TNS best 41429.5 last 41429.5 rows 359 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81_etile__t1-1060927 | ot_s81_etile__t1 | 4_2_tapbal_grt | 0.2 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | hat_gate_after_TT | 4.2 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | postcts_gate_FF | 3.0 | last meaningful line 0.0 h ago (1110/1110 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_2_route | 4.2 | last meaningful line 0.3 h ago (259/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | 5_3_fillcell | 3.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 4.3 | drt_violations best 3012 last 3012 rows 2 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | postcts_gate_FF | 2.8 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | 5_2_route | 4.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1270712-2939 | 1270712 | 5_1_grt | 5.9 | grt_hold_TNS best 16252.7 last 16252.7 rows 5 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1409133-21945 | 1409133 | route-driver | 0.1 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 5.9 | drt_violations best 15197 last 15197 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-1635549-22155 | 1635549 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 5.5 | last meaningful line 0.2 h ago (641/641 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 5.5 | last meaningful line 0.2 h ago (325/325 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 5.3 | drt_violations best 80974 last 80974 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 4.9 | last meaningful line 0.2 h ago (327/327 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | otc-559836-10559 | 559836 | session | 0.4 | last meaningful line 0.3 h ago (4305/4305 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2599513_pg_61723 | so_2599513_pg_61723 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_87724_pg_55327 | so_87724_pg_55327 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 6_report | 10.6 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (6109/6109 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6137/6137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2910692 | cbn_q01 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 3.5 | last meaningful line 0.2 h ago (282/1290 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (5700/5700 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | tt_setup_repair | 0.9 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | hat_gate_before_TT | 3.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 14.9 | last meaningful line 0.1 h ago (7943/7943 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-glue-3818636 | glue | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (1913/1913 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | pregrt_ff_hold | 2.7 | last meaningful line 0.0 h ago (376/376 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (492/492 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (7816/7816 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | pregrt_ff_hold | 5.5 | repair_TNS best 6991.73 last 6991.73 rows 72 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (280/1290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | tt_setup_repair_grt | 6.9 | last meaningful line -0.0 h ago (525/525 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | pregrt_ff_hold | 3.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 3_3_place_gp | 2.2 | overflow best 0.0988 last 0.0988 rows 91 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-134627 | sle_stm_v1 | 3_3_place_gp | 1.5 | overflow best 0.2074 last 0.211 rows 31 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (3927/3927 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (258/259 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (697/703 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | tt_setup_measure_grt | 3.7 | last meaningful line -0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_3_fillcell | 3.1 | last meaningful line 0.2 h ago (26/26 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2100709 | slw_fe_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | 3_3_place_gp | 1.5 | overflow best 0.0998 last 0.0998 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 8.2 | repair_TNS best 437478 last 437478 rows 961 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-1484230 | slw_st_a_v1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-2543404 | slw_st_a_v2 | 3_3_place_gp | 0.4 | overflow best 0.4434 last 0.4447 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 5.0 | last meaningful line 0.4 h ago (326/326 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 20.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 6.4 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_2278248_pg_73362 | so_2278248_pg_73362 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 7.5 | drt_violations best 182170 last 182170 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 7.4 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 16.4 | last meaningful line 0.3 h ago (285/285 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 11.8 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-3264838 | hd_lep0N_h | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3350131 | hd_lep0N_w | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (150/150 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 6.2 | last meaningful line 0.5 h ago (318/1322 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 18.0 | last meaningful line 1.3 h ago (286/287 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 5.1 | last meaningful line 0.1 h ago (7772/7772 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 8.4 | last meaningful line 0.1 h ago (1815/1821 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 6.2 | drt_violations best 103706 last 103706 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 6.7 | repair_Remaining best 157658 last 157658 rows 286 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | tt_setup_repair | 10.4 | repair_TNS best 1672.36 last 1672.36 rows 1398 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | hat_gate_before_TT | 11.9 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (11896/11896 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 4.3 | last meaningful line 4.3 h ago (2/2 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 6.1 | repair_TNS best 19863.8 last 19863.8 rows 11 | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc9 | otc-1035222-403 | 1035222 | 5_1_grt | 6.1 | last meaningful line 0.3 h ago (1280/2289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 1.4 | last meaningful line 1.0 h ago (90/90 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3351210-3607 | 3351210 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3365756-2662 | 3365756 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3369030-19588 | 3369030 | insert | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3369172-11280 | 3369172 | TT | 0.0 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3370469-13890 | 3370469 | 5_3_fillcell | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 6.5 | last meaningful line 0.1 h ago (429/429 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 6.8 | last meaningful line 0.3 h ago (284/285 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | so_3096191_ff_43378 | so_3096191_ff_43378 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | so_3096191_tt_43378 | so_3096191_tt_43378 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | generate_abstract | 9.4 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 7.7 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | eco-guard-drt-16593 | eco-guard-drt | 5_2_route | 0.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 5.4 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_94983_ff_61636 | so_94983_ff_61636 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel2 | so_94983_tt_61636 | so_94983_tt_61636 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 29.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 11.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 11.3 | drt_violations best 2363 last 2363 rows 16 | before-window best 4496, window best 2363 | PROGRESS: drt_violations improved 47.4 % in window |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 6.5 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 72660 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 9.8 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 16.0 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 211103 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 11.8 | drt_violations best 77351 last 77351 rows 2 | before-window best 314981, window best 77351 | PROGRESS: drt_violations improved 75.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 11.6 | last meaningful line 0.1 h ago (3678/3678 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 15.9 | drt_violations best 40954 last 40954 rows 7 | before-window best 595832, window best 40954 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 20.2 | drt_violations best 302204 last 302204 rows 6 | before-window best 311302, window best 302204 | PROGRESS: drt_violations improved 2.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 19.9 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 5_1_grt | 2.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 3.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 63.1 | drt_violations best 156703 last 156703 rows 2 | before-window best 538865, window best 156703 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.2 | last meaningful line 0.0 h ago (11612/11613 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 5_1_grt | 4.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 16.0 | last meaningful line 0.1 h ago (1955/1955 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-3422779-21578 | 3422779 | 5_1_grt | 0.2 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 6.6 | last meaningful line 0.3 h ago (2394/2394 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-180610-11730 | 180610 | 5_2_route | 6.6 | last meaningful line 1.0 h ago (320/321 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 6.7 | last meaningful line 0.4 h ago (329/329 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 6.3 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 22.0 | drt_violations best 4907 last 4907 rows 4 | before-window best 142073, window best 4907 | PROGRESS: drt_violations improved 96.5 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 11.7 | drt_violations best 1390 last 1390 rows 9 | before-window best 117649, window best 1390 | PROGRESS: drt_violations improved 98.8 % in window |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 10.6 | last meaningful line 0.2 h ago (12901/12901 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 11.9 | drt_violations best 1 last 1 rows 47 | before-window best 1723, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

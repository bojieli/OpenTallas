# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 18, 'YOUNG': 122, 'NO-DATA': 24, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 26, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 20.6 | last meaningful line 19.5 h ago (56/522 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.9 | last meaningful line 9.5 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.5 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 6.1 | last meaningful line 5.5 h ago (156/209 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 6.1 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 13.0 | last meaningful line 11.0 h ago (56/470 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 7.4 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 5.5 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 17.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 6.5 | grt rounds 4 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 6.3 | grt rounds 2 overflow 5:21555 -> 10:9114 | GRT-LABEL: DESIGN-FAIL: overflow 9114 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 5.8 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 5.1 | grt rounds 3 overflow 5:15310 -> 10:6917 -> 15:5716 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 4.6 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 5.3 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 6.2 | grt rounds 8 overflow 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 3.6 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 11.6 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 14.0 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 14.6 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 11.7 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 5.8 | grt rounds 3 overflow 5:96391 -> 10:7751 -> 15:5833 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 5.6 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t14_26 | codex2-headdie-route-t14_26 | drt | 2.0 | last meaningful line 0.0 h ago (1491/1491 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_2 | codex2-headdie-route-t15_2 | drt | 1.4 | last meaningful line 0.0 h ago (1089/1089 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 0.8 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_17 | codex2-headdie-route-t16_17 | drt | 0.2 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 0.3 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_27 | codex2-headdie-route-t16_27 | drt | 0.3 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_6 | codex2-headdie-route-t16_6 | drt | 0.1 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_2 | codex2-headdie-route-t17_2 | drt | 0.3 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_3 | codex2-headdie-route-t17_3 | drt | 0.3 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_7 | codex2-headdie-route-t17_7 | drt | 0.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | pregrt_ff_hold | 0.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2__t1-3586059 | ot_s81_spine_h10r2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 2.6 | overflow best 0.2982 last 0.3255 rows 485 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3499551 | sle_fw_v2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-2347774 | sle_sc_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3595364 | sle_st_a_v2 | rtl_lint | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3199156 | slw_st_b_v1 | 1_2_yosys | 0.3 | last meaningful line -0.0 h ago (2283/2283 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_3_place_gp | 1.4 | overflow best 0.2611 last 0.2611 rows 29 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_3_place_gp | 1.5 | overflow best 0.2512 last 0.2512 rows 36 | YOUNG: stage 1.0 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5365/5365 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5481/5481 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (12005/12005 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 1.1 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 5.2 | last meaningful line 4.3 h ago (1269/1269 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 4.6 | last meaningful line 4.3 h ago (1269/1269 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-3372686-30344 | 3372686 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3605520-8650 | 3605520 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | vibrant_ellis | vibrant_ellis | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 6.5 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1625657-18693 | 1625657 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3541694-25924 | 3541694 | 5_2_route | 3.0 | drt_violations best 3358 last 3358 rows 12 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | so_830284_pg_53794 | so_830284_pg_53794 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | codex2-headdie-route-t17_27 | codex2-headdie-route-t17_27 | drt | 0.8 | last meaningful line 0.0 h ago (1195/1195 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t18_8 | codex2-headdie-route-t18_8 | drt | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_12 | codex2-headdie-route-t19_12 | drt | 0.0 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 5.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | selrange | 2.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 11.7 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.8 h < 2.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 5.0 | drt_violations best 11888 last 11888 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | pregrt_ff_hold | 15.9 | repair_TNS best 131001 last 131001 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | generate_abstract | 4.0 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t25-2561092 | slice_station__t25 | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (631/631 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | postcts_gate_TT | 2.8 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (257/258 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | 5_2_route | 2.8 | drt_violations best 788 last 788 rows 2 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 4.0 | drt_violations best 14920 last 14920 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | postcts_gate_TT | 2.5 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | postcts_gate_FF | 3.9 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 5.7 | last meaningful line 0.0 h ago (2472/2472 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 5.6 | drt_violations best 87795 last 87795 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 5.3 | last meaningful line 0.2 h ago (639/639 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 5.3 | last meaningful line 0.3 h ago (323/323 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 5.1 | last meaningful line 0.2 h ago (300/301 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 4.7 | last meaningful line 0.2 h ago (325/325 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | otc-559836-10559 | 559836 | session | 0.1 | last meaningful line 0.1 h ago (4305/4305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-754517-11638 | 754517 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-761416-18792 | 761416 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2599513_pg_61723 | so_2599513_pg_61723 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_607442_ff_90544 | so_607442_ff_90544 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_607442_tt_90544 | so_607442_tt_90544 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | so_87724_pg_55327 | so_87724_pg_55327 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_3_fillcell | 10.4 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6046/6046 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2910692 | cbn_q01 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-2910682 | cbn_q01 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (278/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5424/5424 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5451/5451 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 14.6 | last meaningful line 0.1 h ago (7916/7916 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 5.2 | repair_Viol best 1132 last 1132 rows 211 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (280/1285 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | tt_setup_repair | 2.8 | repair_TNS best 1.582 last 1.582 rows 167 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 3_3_place_gp | 2.0 | overflow best 0.1623 last 0.1645 rows 68 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-134627 | sle_stm_v1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3867/3867 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | 5_1_grt | 3.4 | repair_Remaining best 169728 last 169728 rows 5 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | pregrt_ff_hold | 2.8 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | tt_setup_repair_grt | 3.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | hat_gate_before_TT | 2.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2100709 | slw_fe_v1 | port_bind | 0.4 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2258494 | slw_hc2 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 8.0 | repair_TNS best 630970 last 630970 rows 705 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-1484230 | slw_st_a_v1 | 3_3_place_gp | 0.6 | overflow best 0.2155 last 0.2155 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-2543404 | slw_st_a_v2 | 2_3_floorplan_tapcell | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 3.3 |  | NO-DATA: no log found |  |
| epyc8 | flamboyant_mendel | flamboyant_mendel | final-u0-ff | 0.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 4.7 | last meaningful line 0.2 h ago (326/326 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 20.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 6.2 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2278248_pg_73362 | so_2278248_pg_73362 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 7.2 | last meaningful line 0.7 h ago (1296/1297 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 7.2 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 16.2 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 11.6 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (318/320 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 17.7 | last meaningful line 1.0 h ago (286/287 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 4.8 | last meaningful line 0.2 h ago (7538/7538 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (1760/1760 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 6.0 | drt_violations best 103706 last 103706 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | tt_setup_repair | 10.2 | repair_TNS best 45415.8 last 45415.8 rows 732 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | abstract_exact | 10.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | tt_setup_repair_grt | 11.7 | repair_Violations best 241 last 299 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (11820/11820 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 4.0 | last meaningful line 4.0 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 5.9 | repair_TNS best 21441.4 last 21441.4 rows 4 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | otc-1035222-403 | 1035222 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (1280/1282 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 1.2 | last meaningful line 0.8 h ago (90/90 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 5.2 | last meaningful line 1.0 h ago (326/327 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 6.2 | last meaningful line 0.4 h ago (382/382 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 6.5 | last meaningful line 0.3 h ago (282/283 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | abstract_exact | 9.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 7.4 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | 5_2_route | 4.3 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | abstract_exact | 4.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | 5_2_route | 4.3 | last meaningful line 0.2 h ago (265/266 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | 5_2_route | 4.3 | drt_violations best 7692 last 7692 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 6_report | 4.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | 5_2_route | 4.4 | drt_violations best 13042 last 13042 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | 5_2_route | 4.4 | drt_violations best 12634 last 12634 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | 5_2_route | 4.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 5.2 |  | NO-DATA: no log found |  |
| intel2 | so_2245724_pg_90062 | so_2245724_pg_90062 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_3803111_ff_56154 | so_3803111_ff_56154 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_3803111_tt_56154 | so_3803111_tt_56154 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_40491_pg_9041 | so_40491_pg_9041 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 29.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 11.4 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 11.0 | drt_violations best 2363 last 2363 rows 16 | before-window best 5454, window best 2363 | PROGRESS: drt_violations improved 56.7 % in window |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 6.3 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 77675 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 9.5 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 15.7 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 238154 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 11.5 | drt_violations best 77351 last 77351 rows 2 | before-window best 314981, window best 77351 | PROGRESS: drt_violations improved 75.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 11.6 | last meaningful line 0.1 h ago (3678/3678 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 15.9 | drt_violations best 40954 last 40954 rows 7 | before-window best 595832, window best 40954 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 19.9 | drt_violations best 302204 last 302204 rows 6 | before-window best 311302, window best 302204 | PROGRESS: drt_violations improved 2.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 19.6 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | tt_setup_repair_grt | 3.6 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 62.9 | drt_violations best 156703 last 156703 rows 2 | before-window best 538865, window best 156703 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 7.0 | last meaningful line 0.2 h ago (11331/11331 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | tt_setup_repair | 2.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 68 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_2_route | 2.9 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 15.8 | last meaningful line 0.1 h ago (1949/1949 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 6.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 6.3 | last meaningful line 0.0 h ago (2394/2394 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-180610-11730 | 180610 | 5_2_route | 6.3 | last meaningful line 0.7 h ago (320/321 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 6.6 | drt_violations best 0 last 0 rows 40 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 6.5 | last meaningful line 0.1 h ago (329/329 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 6.0 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 9.2 | drt_violations best 0 last 0 rows 9 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 21.8 | drt_violations best 21000 last 21000 rows 3 | before-window best 142073, window best 21000 | PROGRESS: drt_violations improved 85.2 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 11.5 | drt_violations best 1723 last 1723 rows 7 | before-window best 117649, window best 1723 | PROGRESS: drt_violations improved 98.5 % in window |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 10.4 | last meaningful line 0.3 h ago (12899/12899 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 11.6 | drt_violations best 1 last 1 rows 47 | before-window best 17741, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

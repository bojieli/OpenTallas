# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'UNSIGNABLE': 1, 'GRT-LABEL': 16, 'YOUNG': 128, 'NO-DATA': 23, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 22, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 20.1 | last meaningful line 19.0 h ago (56/521 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.4 | last meaningful line 9.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 9.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 5.6 | last meaningful line 5.0 h ago (156/207 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 5.6 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 12.5 | last meaningful line 10.5 h ago (56/469 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 5.0 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 17.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 6.0 | grt rounds 4 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc13 | otc-997096-1094 | 997096 | 5_1_grt | 5.8 | grt rounds 2 overflow 5:21555 -> 10:9114 | GRT-LABEL: DESIGN-FAIL: overflow 9114 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 5.3 | grt rounds 3 overflow 5:10588 -> 10:8635 -> 15:7841 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 4.6 | grt rounds 3 overflow 5:15310 -> 10:6917 -> 15:5716 | GRT-LABEL: DESIGN-FAIL: overflow 6917 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 4.1 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 4.8 | grt rounds 9 overflow 20:1795 -> 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 5.7 | grt rounds 8 overflow 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 3.1 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 11.1 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 13.5 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 14.1 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 5.3 | grt rounds 3 overflow 5:96391 -> 10:7751 -> 15:5833 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 5.1 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t12_2 | codex2-headdie-route-t12_2 | drt | 3.7 | last meaningful line 0.0 h ago (1397/1397 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_25 | codex2-headdie-route-t14_25 | drt | 1.5 | last meaningful line 0.0 h ago (1435/1435 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_26 | codex2-headdie-route-t14_26 | drt | 1.5 | last meaningful line 0.0 h ago (1117/1117 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_2 | codex2-headdie-route-t15_2 | drt | 0.9 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_5 | codex2-headdie-route-t15_5 | drt | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t15_9 | codex2-headdie-route-t15_9 | drt | 0.1 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 0.3 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_12 | codex2-headdie-route-t16_12 | drt | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_26 | codex2-headdie-route-t16_26 | drt | 0.2 | last meaningful line 0.0 h ago (601/601 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_5 | codex2-headdie-route-t16_5 | drt | 0.2 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_9 | codex2-headdie-route-t16_9 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_12 | codex2-headdie-route-t17_12 | drt | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 6.9 | last meaningful line 1.8 h ago (272/1281 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 2.1 | overflow best 0.2982 last 0.4456 rows 358 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1539899 | sle_hc0 | postplace_setup | 1.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl115da35f-2347774 | sle_sc_v1 | 3_3_place_gp | 0.7 | overflow best 0.3482 last 0.3482 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_3_place_gp | 0.9 | overflow best 0.5761 last 0.5761 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.5752 last 0.5752 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 4.1 | last meaningful line 0.3 h ago (11976/11976 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 10.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 5.8 | drt_violations best 102998 last 102998 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 4.7 | last meaningful line 3.8 h ago (1269/1269 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 4.1 | last meaningful line 3.8 h ago (1269/1269 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | recursing_antonelli | recursing_antonelli | fresh | 4.4 | last meaningful line 0.3 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2937435_pg_15348 | so_2937435_pg_15348 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 6.0 | drt_violations best 79877 last 79877 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1174089-29904 | 1174089 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1296608-19020 | 1296608 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3541694-25924 | 3541694 | 5_2_route | 2.5 | drt_violations best 4235 last 4235 rows 11 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | so_560942_pg_71818 | so_560942_pg_71818 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_830284_pg_53794 | so_830284_pg_53794 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | codex2-headdie-route-t17_27 | codex2-headdie-route-t17_27 | drt | 0.3 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t17_6 | codex2-headdie-route-t17_6 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t18_1 | codex2-headdie-route-t18_1 | drt | 0.1 | last meaningful line 0.0 h ago (1041/1041 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t18_13 | codex2-headdie-route-t18_13 | drt | 0.0 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | selrange | 1.7 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 11.2 | repair_TNS best 40496.2 last 40496.2 rows 307 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 4.5 | last meaningful line 0.3 h ago (270/271 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | tt_setup_repair | 15.4 | repair_Violations best 13824 last 13824 rows 15 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-native5m-487824 | native5m | abstract_exact | 11.6 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | 5_2_route | 3.5 | drt_violations best 3492 last 3492 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t25-2561092 | slice_station__t25 | pregrt_ff_hold | 1.8 | repair_TNS best 2977.09 last 2977.09 rows 38 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | 5_1_grt | 2.3 | last meaningful line 0.1 h ago (281/507 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | 5_2_route | 2.3 | drt_violations best 5855 last 5855 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | 5_2_route | 3.5 | drt_violations best 14920 last 14920 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (1672/1704 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (1657/1683 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | ot-rb-2599513-1-seed.drc | ot-rb-2599513-1-seed.drc | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 5.2 | last meaningful line 0.2 h ago (2442/2442 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 5.1 | drt_violations best 87795 last 87795 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 4.8 | last meaningful line 0.2 h ago (637/637 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 4.8 | last meaningful line 0.4 h ago (280/280 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 4.6 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 4.2 | last meaningful line 0.2 h ago (323/323 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 10.0 |  | NO-DATA: no log found |  |
| epyc7 | so_4116754_pg_61385 | so_4116754_pg_61385 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_87724_pg_55327 | so_87724_pg_55327 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-3056957 | cbf_q00 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl870de686-1555968 | cbf_q00 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2910692 | cbn_q01 | 3_3_place_gp | 1.3 | overflow best 0.3065 last 0.3065 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-2910682 | cbn_q01 | 3_4_place_resized | 1.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | pregrt_ff_hold | 2.3 | repair_TNS best 7912.04 last 7912.04 rows 912 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (4944/4944 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (4964/4964 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (1844/1883 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 14.1 | last meaningful line 0.1 h ago (7804/7804 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 5.1 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | tt_setup_repair | 4.8 | repair_Viol best 172 last 172 rows 31 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | pregrt_ff_hold | 4.1 | last meaningful line 0.1 h ago (1854/1854 lines) | YOUNG: evidence 0.6 h < 2.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (5303/5303 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 3_2_place_iop | 1.5 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-3144858 | sle_hc0 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv4242de79-410878 | sle_st_a_v2 | 3_3_place_gp | 0.6 | overflow best 0.0982 last 0.0982 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-134627 | sle_stm_v1 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | tt_setup_repair_grt | 3.2 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (5080/5080 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | postcts_gate_FF | 3.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (682/708 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (575/607 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9983 last 0.9983 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2258494 | slw_hc2 | 3_3_place_gp | 1.6 | overflow best 0.0986 last 0.0987 rows 426 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 7.5 | repair_TNS best 1.18827e+06 last 1.18827e+06 rows 216 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-1484230 | slw_st_a_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (370/370 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 4.2 | last meaningful line 0.4 h ago (322/322 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 19.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_1_grt | 5.7 | last meaningful line 0.3 h ago (258/266 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | so_2278248_pg_73362 | so_2278248_pg_73362 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | vigorous_noyce | vigorous_noyce | 6_1_merge | 2.5 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 6.7 | last meaningful line 0.5 h ago (1294/1295 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 6.7 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | postcts_gate_FF | 15.7 | last meaningful line 0.0 h ago (76110/76110 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 11.1 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 5.4 | last meaningful line 0.2 h ago (182/182 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 17.2 | last meaningful line 0.8 h ago (284/285 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (6573/6573 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 7.7 | last meaningful line 0.2 h ago (1753/1753 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 5.5 | last meaningful line 0.5 h ago (296/297 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 5.9 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | tt_setup_repair | 9.7 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | hat_gate_before_TT | 11.2 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 6_report | 10.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 11.2 | last meaningful line 0.4 h ago (2575/2592 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (11371/11371 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 3.5 | last meaningful line 3.5 h ago (2/2 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 5.4 | repair_TNS best 23178.5 last 23178.5 rows 9 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | otc-1035222-403 | 1035222 | 5_1_grt | 5.4 | last meaningful line 0.1 h ago (1160/1160 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 5.8 | repair_TNS best 201175 last 201175 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-1539853-4955 | 1539853 | merged_2 | 1.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-180610-11730 | 180610 | 5_2_route | 5.8 | last meaningful line 0.3 h ago (320/321 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 0.7 | last meaningful line 0.3 h ago (90/90 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1925592-4556 | 1925592 | 3_3_place_gp | 0.7 | overflow best 0.2102 last 0.2102 rows 42 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 4.7 | last meaningful line 0.8 h ago (324/325 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3048103-21932 | 3048103 | 5_2_route | 4.0 | last meaningful line 0.5 h ago (300/301 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | 5_2_route | 5.7 | last meaningful line 1.0 h ago (300/301 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 6.0 | last meaningful line 0.3 h ago (278/279 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 6.0 | last meaningful line 0.4 h ago (325/325 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 8.7 | drt_violations best 4520 last 4520 rows 2 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (282/283 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (271/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | generate_abstract | 4.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | 5_2_route | 3.8 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-2911994 | slice_station__t23 | abstract_exact | 3.8 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (265/266 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 5_2_route | 3.9 | drt_violations best 7813 last 7813 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (276/277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | 5_2_route | 3.9 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | postcts_gate_TT | 4.2 | last meaningful line 0.0 h ago (990/990 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (269/270 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | otc-3585348-21684 | 3585348 | shorts | 3.3 |  | NO-DATA: empty log |  |
| intel2 | so_2245724_ff_90062 | so_2245724_ff_90062 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_2245724_tt_90062 | so_2245724_tt_90062 | signoff | 0.1 |  | NO-DATA: empty log |  |
| intel2 | so_3521222_pg_6355 | so_3521222_pg_6355 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_40491_pg_9041 | so_40491_pg_9041 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 29.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 10.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 10.5 | drt_violations best 2363 last 2363 rows 16 | before-window best 28651, window best 2363 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 9.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 15.2 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 256879 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 11.0 | drt_violations best 77351 last 77351 rows 2 | before-window best 314981, window best 77351 | PROGRESS: drt_violations improved 75.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 11.1 | last meaningful line 0.1 h ago (3628/3628 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 15.4 | drt_violations best 44706 last 44706 rows 6 | before-window best 595832, window best 44706 | PROGRESS: drt_violations improved 92.5 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 19.4 | drt_violations best 302204 last 302204 rows 6 | before-window best 311302, window best 302204 | PROGRESS: drt_violations improved 2.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 19.1 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 9.9 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | pregrt_ff_hold | 2.7 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 62.4 | drt_violations best 156703 last 156703 rows 2 | before-window best 538865, window best 156703 | PROGRESS: drt_violations improved 70.9 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.5 | last meaningful line 0.2 h ago (11264/11264 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 4_2_tapbal_grt | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 5_1_grt | 2.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_2_route | 2.4 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 15.3 | last meaningful line 0.1 h ago (1896/1896 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 6.1 | drt_violations best 13963 last 13963 rows 3 | before-window best 117956, window best 13963 | PROGRESS: drt_violations improved 88.2 % in window |  |
| epyc9 | otc-767090-20162 | 767090 | 5_1_grt | 5.5 | grt_hold_TNS best 0 last 0 rows 4 | PROGRESS: grt_hold_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_2_route | 8.9 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 21.3 | drt_violations best 30579 last 30579 rows 2 | before-window best 142073, window best 30579 | PROGRESS: drt_violations improved 78.5 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 11.0 | drt_violations best 2111 last 2111 rows 5 | before-window best 117649, window best 2111 | PROGRESS: drt_violations improved 98.2 % in window |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 9.9 | last meaningful line 0.3 h ago (12872/12872 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 11.1 | drt_violations best 1 last 1 rows 47 | before-window best 27633, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

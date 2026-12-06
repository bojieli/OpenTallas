# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-05 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 15, 'YOUNG': 127, 'NO-DATA': 21, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 23, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 18.1 | last meaningful line 17.0 h ago (56/504 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.4 | last meaningful line 7.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 3.6 | last meaningful line 3.0 h ago (156/199 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -799.95 ps (< -300, gate TT >= -42); job age 3.6 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 10.5 | last meaningful line 8.5 h ago (56/71 lines) | NO-PROGRESS: no new non-iteration log line for 8.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| intel2 | eco2-base-291400 | eco2-base | signoff | 6.0 | last meaningful line 6.0 h ago (2/2 lines) | NO-PROGRESS: no new non-iteration log line for 6.0 h | REPORTED (cancel next pass) |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 3.0 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 15.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 4.0 | grt rounds 3 overflow 5:22647 -> 10:9041 -> 15:7362 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t75-2011398 | ot_s81sl_leaf__t75 | 5_1_grt | 9.0 | grt rounds 2 overflow 5:79130 -> 10:30718 | GRT-LABEL: DESIGN-FAIL: overflow 30718 at round 10 > 1000 |  |
| epyc7 | otc-1051393-16858 | 1051393 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:10588 -> 10:8635 | GRT-LABEL: DESIGN-FAIL: overflow 8635 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:9524 -> 10:7589 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 2.8 | grt rounds 6 overflow 5:1871 -> 10:1979 -> 15:1848 -> 20:1795 -> 25:2272 -> 30:1811 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 3.7 | grt rounds 6 overflow 5:3396 -> 10:3338 -> 15:3242 -> 20:3386 -> 25:4028 -> 30:3705 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 4.2 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 9.1 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 11.5 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 12.1 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 9.2 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1129942-20381 | 1129942 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:96391 -> 10:7751 | GRT-LABEL: DESIGN-FAIL: overflow 7751 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:92906 -> 10:7546 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t12_2 | codex2-headdie-route-t12_2 | drt | 1.7 | last meaningful line 0.0 h ago (795/795 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t12_26 | codex2-headdie-route-t12_26 | drt | 1.1 | last meaningful line 0.0 h ago (988/988 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_1 | codex2-headdie-route-t13_1 | drt | 0.8 | last meaningful line 0.0 h ago (835/835 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_2 | codex2-headdie-route-t13_2 | drt | 0.5 | last meaningful line 0.0 h ago (517/517 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_24 | codex2-headdie-route-t13_24 | shorts | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_26 | codex2-headdie-route-t13_26 | drt | 0.6 | last meaningful line 0.0 h ago (476/476 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_27 | codex2-headdie-route-t13_27 | drt | 0.3 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t13_7 | codex2-headdie-route-t13_7 | drt | 0.0 | last meaningful line -0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_10 | codex2-headdie-route-t14_10 | drt | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_17 | codex2-headdie-route-t14_17 | drt | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_20 | codex2-headdie-route-t14_20 | drt | 0.1 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t14_3 | codex2-headdie-route-t14_3 | drt | 0.1 | last meaningful line 0.0 h ago (350/350 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 4.9 | last meaningful line 0.2 h ago (163/163 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (11800/11800 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | eco2-base-1084159 | eco2-base | - | 8.0 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | frosty_wing | frosty_wing | admission | 2.9 | last meaningful line 0.1 h ago (313/313 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | funny_mccarthy | funny_mccarthy | 5_2_route | 3.2 | drt_violations best 1379 last 1379 rows 2 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | ot-rb-2937435-1-seed.drc | ot-rb-2937435-1-seed.drc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 3.8 | last meaningful line 0.7 h ago (290/291 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | otc-2384387-16234 | 2384387 | run | 2.8 | last meaningful line 1.8 h ago (1269/1269 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 2.7 | last meaningful line 1.8 h ago (1269/1269 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 2.1 | last meaningful line 1.8 h ago (1269/1269 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-413167-23002 | 413167 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | recursing_antonelli | recursing_antonelli | 5_2_route | 2.4 | drt_violations best 19311 last 19311 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | so_4182701_pg_42769 | so_4182701_pg_42769 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1872/1872 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-361604 | sle_fw_v2 | abstract_exact | 17.5 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-3678140 | sle_fw_v2 | generate_abstract | 18.3 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2970374 | slw_fe_v1 | 6_report | 18.8 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1621737-31546 | 1621737 | 5_2_route | 2.6 | drt_violations best 87795 last 87795 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 13.4 | drt_violations best 158189 last 158189 rows 3 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-3495017-20347 | 3495017 | so2-launch | 0.6 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3541694-25924 | 3541694 | 5_2_route | 0.5 | drt_violations best 62630 last 62630 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | otc-3719060-29370 | 3719060 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3749665-2944 | 3749665 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3818232-16481 | 3818232 | parent_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3892846-15005 | 3892846 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-997096-1094 | 997096 | 4_1_cts | 3.8 | repair_Violations best 1671 last 1671 rows 19 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | so_3643534_pg_49519 | so_3643534_pg_49519 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3902714_ff_11643 | so_3902714_ff_11643 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_3902714_tt_11643 | so_3902714_tt_11643 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | codex2-headdie-route-t12_1 | codex2-headdie-route-t12_1 | drt | 2.4 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t13_25 | codex2-headdie-route-t13_25 | drt | 0.8 | last meaningful line 0.0 h ago (927/927 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t14_2 | codex2-headdie-route-t14_2 | drt | 0.4 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t14_27 | codex2-headdie-route-t14_27 | drt | 0.4 | last meaningful line 0.0 h ago (659/659 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-1872124 | dsdv_slice_c1x_C__t9 | synth_odb_v | 3.0 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | synth_odb_v | 2.8 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-hd_ctl_n-2784812 | hd_ctl_n | 5_2_route | 2.7 | last meaningful line 0.2 h ago (253/254 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | postcts_gate_TT | 2.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t1-2799964 | ot_s81_etile__t1 | 5_2_route | 1.4 | drt_violations best 5294 last 5294 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t60-2292827 | ot_s81sl_leaf__t60 | hat_gate_before_TT | 8.9 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t20-2706909 | slice_station__t20 | postcts_gate_FF | 1.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t27-2778416 | slice_station__t27 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (4175/4175 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-1804366 | slice_station__t29 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2697/2697 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__clc7772371-2871846 | slice_station__t29 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1476/1476 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl1653104c-1860427 | slice_station__t30 | pregrt_ff_hold | 0.3 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-slice_station__t30__cl6a190133-2598501 | slice_station__t30 | hat_gate_after_FF | 1.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t31-2302028 | slice_station__t31 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t40__clc8fb2c8c-2233819 | slice_station__t40 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t46-1815828 | slice_station__t46 | 5_2_route | 1.8 | drt_violations best 3726 last 3726 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-slice_station__t48-2805053 | slice_station__t48 | 5_2_route | 1.4 | last meaningful line 0.1 h ago (220/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-2599513-0-digest | ot-rb-2599513-0-digest | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 3.2 | last meaningful line 0.3 h ago (2355/2355 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 3.1 | last meaningful line 0.3 h ago (287/288 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-1766332-15522 | 1766332 | grt | 3.0 | last meaningful line 1.3 h ago (1321/1364 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 2.8 | last meaningful line 0.2 h ago (582/582 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 2.8 | last meaningful line 0.2 h ago (270/270 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-3210106-28090 | 3210106 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3269643-4504 | 3269643 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (1284/2303 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 2.2 | last meaningful line 0.3 h ago (271/271 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-761242-20810 | 761242 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 5_2_route | 7.9 | drt_violations best 26926 last 26926 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (7556/7556 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4551/4551 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 12.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (11096/11096 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-2972430 | kit | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v8e-2681704 | kv3_pv_v8e | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (6460/6460 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-330607 | ot_s81sl_leaf__t51 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-4168832 | sle_ctl | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t14-2884737 | slice_station__t14 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (2319/2319 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t42__cl4bd1432c-2204289 | slice_station__t42 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (3702/3702 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t43-197299 | slice_station__t43 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t44-2531319 | slice_station__t44 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t49-3622789 | slice_station__t49 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (4656/4656 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cl39451317-2693743 | slice_station__t50 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (4013/4013 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t6__cl54a9ceeb-294194 | slice_station__t6 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (2652/2652 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-155405 | slice_station__t7 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | 4_1_cts | 5.5 | last meaningful line 0.3 h ago (5490/5490 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-888516 | slw_hc3 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | eco2-base-3176505 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-2278248-0-digest | ot-rb-2278248-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1059452-15734 | 1059452 | run | 1.9 | last meaningful line 1.8 h ago (238/238 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 2.2 | last meaningful line 0.2 h ago (314/314 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3691145-29532 | 3691145 | run | 2.4 | last meaningful line 1.8 h ago (238/238 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 17.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_1_grt | 3.7 | last meaningful line 0.4 h ago (227/227 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | recursing_wozniak | recursing_wozniak | 5_2_route | 0.8 | drt_violations best 19693 last 19693 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | vigorous_noyce | vigorous_noyce | 5_2_route | 0.5 | last meaningful line 0.1 h ago (245/246 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 4.7 | last meaningful line 0.2 h ago (1284/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 4.7 | last meaningful line 0.3 h ago (1294/1295 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | postcts_gate_TT | 13.7 | last meaningful line -0.0 h ago (72305/72305 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 9.1 | last meaningful line 0.2 h ago (90/90 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | tt_setup_repair | 3.4 | repair_Violations best 6869 last 6901 rows 59 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 15.2 | last meaningful line 0.8 h ago (276/277 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3-1366479 | kv3_pv_v3 | 5_1_grt | 14.8 | last meaningful line 1.5 h ago (282/1292 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v7-2644815 | kv3_pv_v7 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (6319/6319 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 5.7 | last meaningful line 0.1 h ago (1737/1737 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_l1__cl5ea486db-2708516 | sle_su_l1 | 5_2_route | 8.3 | drt_violations best 89124 last 89124 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 1.5 | last meaningful line 1.5 h ago (2/2 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 3.4 | last meaningful line 0.1 h ago (2426/2426 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 3.8 | grt_hold_TNS best 218812 last 218812 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 3.8 | last meaningful line 0.4 h ago (322/322 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | otc-1926421-16904 | 1926421 | 5_2_route | 2.7 | last meaningful line 0.8 h ago (316/317 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-3048103-21932 | 3048103 | 5_2_route | 2.0 | last meaningful line 0.3 h ago (286/287 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 3.7 | last meaningful line 0.3 h ago (374/374 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3647462-30763 | 3647462 | 5_2_route | 4.1 | drt_violations best 117956 last 117956 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_1_grt | 4.0 | last meaningful line 3.8 h ago (202/318 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 4.0 | last meaningful line 0.2 h ago (276/276 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-397412-6346 | 397412 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-767090-20162 | 767090 | pad_grt | 3.5 | last meaningful line 0.3 h ago (2463/2463 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl89936551_h-3632095 | cbx_q10 | 5_2_route | 6.7 | drt_violations best 34875 last 34875 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | dpkit-cbx_q10__cl94a12200_h-3371114 | cbx_q10 | 5_2_route | 6.9 | drt_violations best 33350 last 33350 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | postcts_gate_FF | 4.9 | last meaningful line 0.0 h ago (1316/1316 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t12-2909707 | slice_station__t12 | 5_2_route | 1.8 | drt_violations best 2494 last 2494 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-slice_station__t17-2525816 | slice_station__t17 | generate_abstract | 2.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t18-2912550 | slice_station__t18 | tt_setup_repair_grt | 1.8 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t21-2532257 | slice_station__t21 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (226/227 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t22-2912574 | slice_station__t22 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (545/545 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t23-2911994 | slice_station__t23 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (218/218 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cl66b71008-2913677 | slice_station__t24 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (558/562 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2750569 | slice_station__t24 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t26-2751331 | slice_station__t26 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t28-2751634 | slice_station__t28 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (561/588 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-2313844 | slice_station__t38 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (1636/1636 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t7__cl362204c4-2916021 | slice_station__t7 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (237/238 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t8-2314612 | slice_station__t8 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 7.9 | last meaningful line 0.1 h ago (12774/12774 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-3585348-21684 | 3585348 | macros_only_18 | 1.3 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 27.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 8.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 8.5 | drt_violations best 2448 last 2448 rows 14 | before-window best 167074, window best 2448 | PROGRESS: drt_violations improved 98.5 % in window |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 7.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 13.2 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 351516 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 9.0 | drt_violations best 314981 last 314981 rows 1 | before-window best 314981, window best 314981 | PROGRESS: drt_violations: active iteration at 149538 < best completed total 314981 (in-ite |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2428376 | slw_su_c | postcts_gate_TT | 15.3 | last meaningful line 0.4 h ago (36/36 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 9.1 | last meaningful line 0.0 h ago (3272/3272 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 9.2 | last meaningful line 0.1 h ago (12103/12103 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kit-2185315 | kit | 4_1_cts | 13.4 | last meaningful line 0.0 h ago (11391/11391 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-native5m-487824 | native5m | 5_2_route | 9.6 | drt_violations best 4 last 4 rows 48 | before-window best 61656, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 17.4 | drt_violations best 302204 last 302204 rows 6 | before-window best 328226, window best 302204 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 17.1 | drt_violations best 401521 last 401521 rows 2 | before-window best 626172, window best 401521 | PROGRESS: drt_violations improved 35.9 % in window |  |
| epyc7 | dpkit-slice_station__t40__cl1ea9de02-2781957 | slice_station__t40 | tt_setup_repair | 1.4 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | tt_setup_repair | 1.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 60.4 | drt_violations best 538865 last 538865 rows 1 | before-window best 538865, window best 538865 | PROGRESS: drt_violations: active iteration at 289926 < best completed total 538865 (in-ite |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 13.3 | last meaningful line 0.0 h ago (1822/1822 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-hd_lep0N-2072199 | hd_lep0N | 4_2_tapbal_grt | 5.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | 4_1_cts | 7.7 | last meaningful line 1.0 h ago (16231/16231 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 9.2 | grt_overflow best 0 last 468 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | otc-1035222-403 | 1035222 | 4_1_cts | 3.4 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 19.3 | drt_violations best 142073 last 142073 rows 1 | before-window best 142073, window best 142073 | PROGRESS: drt_violations: active iteration at 54919 < best completed total 142073 (in-iter |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 9.0 | drt_violations best 117649 last 117649 rows 1 | before-window best 117649, window best 117649 | PROGRESS: drt_violations: active iteration at 22176 < best completed total 117649 (in-iter |  |
| intel2 | otc-2306462-24447 | 2306462 | route | 11.6 | last meaningful line 0.1 h ago (3831/3831 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 9.1 | drt_violations best 1 last 1 rows 47 | before-window best 153760, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

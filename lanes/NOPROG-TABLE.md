# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-STUCK': 1, 'GRT-LABEL': 11, 'YOUNG': 137, 'NO-DATA': 31, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 28, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 21.3 | last meaningful line 20.0 h ago (56/524 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 7.0 | grt rounds 9 overflow 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:3517 -> 40:3646 -> 45:3620; best 3620 | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 12.7 | last meaningful line 10.3 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 10.3 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 6.8 | last meaningful line 6.3 h ago (156/212 lines) | NO-PROGRESS: no new non-iteration log line for 6.3 h | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 13.7 | last meaningful line 11.8 h ago (56/472 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc10 | otc-2089336-10042 | 2089336 | 5_1_grt | 6.3 | grt rounds 1 overflow 5:30699 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 18.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-2044908-11395 | 2044908 | 5_1_grt | 0.4 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 7.0 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 5.3 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 6.0 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 4.3 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | 5_1_grt | 15.3 | grt rounds 2 overflow 5:25984 -> 10:6391 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-sle_su_c-1502457 | sle_su_c | 5_1_grt | 12.4 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 6.4 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 1.5 | last meaningful line 0.0 h ago (738/738 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 1.0 | last meaningful line 0.0 h ago (665/665 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_27 | codex2-headdie-route-t16_27 | drt | 1.0 | last meaningful line 0.0 h ago (1053/1053 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_3 | codex2-headdie-route-t16_3 | drt | 0.6 | last meaningful line 0.0 h ago (802/802 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_7 | codex2-headdie-route-t16_7 | shorts | 0.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 0.8 | last meaningful line 0.1 h ago (567/567 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_10 | codex2-headdie-route-t17_10 | drt | 0.3 | last meaningful line 0.0 h ago (287/287 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_17 | codex2-headdie-route-t17_17 | drt | 0.2 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_2 | codex2-headdie-route-t17_2 | drt | 1.1 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_3 | codex2-headdie-route-t17_3 | drt | 1.0 | last meaningful line 0.0 h ago (993/993 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_21 | codex2-headdie-route-t18_21 | drt | 0.2 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_25 | codex2-headdie-route-t18_25 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-149925 | cbf_q00_s2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (1503/1560 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h10r2__t1-3586059 | ot_s81_spine_h10r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.2232 last 0.2232 rows 32 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 3.3 | overflow best 0.2982 last 0.4562 rows 648 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-4169190 | serdes__t4 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (360/360 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3750247 | sle_fw_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9984 last 0.9984 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3499551 | sle_fw_v2 | 3_3_place_gp | 0.8 | overflow best 0.3273 last 0.3273 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 3_1_place_gp_skip_io | 0.8 | overflow best 0.846 last 0.8464 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3199156 | slw_st_b_v1 | 3_3_place_gp | 1.0 | overflow best 0.7402 last 0.7402 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_3_place_gp | 2.1 | overflow best 0.0982 last 0.0982 rows 48 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_4_place_resized | 2.2 | last meaningful line 0.1 h ago (473/473 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5500/5500 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | pregrt_ff_hold | 1.3 | repair_TNS best 6.394 last 6.394 rows 818 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 5.4 | last meaningful line 0.5 h ago (12032/12032 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-538572 | tt_ctlm | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 1.9 | last meaningful line 1.8 h ago (3/3 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 5.9 | last meaningful line 5.0 h ago (1269/1269 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 5.3 | last meaningful line 5.0 h ago (1269/1269 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-3900101-712 | 3900101 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3941981-19201 | 3941981 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3942207-10641 | 3942207 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3942268-11112 | 3942268 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-4050574-24693 | 4050574 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-4088474-11450 | 4088474 | fresh | 0.5 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-4121152-26009 | 4121152 | macros_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc10 | otc-67998-29109 | 67998 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 7.0 | drt_violations best 12362 last 12362 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_h-2213453 | hd_lep0N_h | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | happy_solomon | happy_solomon | global | 0.4 | last meaningful line 0.3 h ago (156/214 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1961105-32587 | 1961105 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1961409-14879 | 1961409 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1987797-7989 | 1987797 | signoff-measure | 0.4 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1994804-3070 | 1994804 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 0.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 0.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 0.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 0.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2005890-7841 | 2005890 | w_0 | 0.4 | last meaningful line 0.2 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2021941-625 | 2021941 | signoff | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2052869-32277 | 2052869 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (253/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2078622-14051 | 2078622 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-2101687-28887 | 2101687 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (246/247 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2170666-31977 | 2170666 | short | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2260793-14971 | 2260793 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2261597-15278 | 2261597 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2409058-20184 | 2409058 | before-FF | 0.2 | last meaningful line 0.0 h ago (463/463 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2459002-16089 | 2459002 | cor_g | 0.2 | last meaningful line 0.0 h ago (156/162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2500458-2814 | 2500458 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2503268-10106 | 2503268 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2526765-10471 | 2526765 | kit_mount | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2582527-25117 | 2582527 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-2648615-20874 | 2648615 | before-FF | 0.0 | last meaningful line 0.0 h ago (463/463 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2670556-11555 | 2670556 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2683962-16167 | 2683962 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | detail-admission | 0.4 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_3 | codex2-headdie-route-t19_3 | drt | 0.5 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t20_14 | codex2-headdie-route-t20_14 | drt | 0.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t20_18 | codex2-headdie-route-t20_18 | drt | 0.1 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t20_21 | codex2-headdie-route-t20_21 | drt | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (5294/5294 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.1 | repair_Viol best 2371 last 2371 rows 310 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.849 last 0.849 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | pregrt_ff_hold | 12.4 | last meaningful line 0.1 h ago (2309/2309 lines) | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 5.7 | drt_violations best 11888 last 11888 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | pregrt_ff_hold | 16.6 | repair_TNS best 20394.1 last 20394.1 rows 86 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-ot_s81_etile__t1-1060927 | ot_s81_etile__t1 | postcts_gate_TT | 0.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2122736 | serdes__t12 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (323/323 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1409133-21945 | 1409133 | route-driver | 0.6 | last meaningful line 0.5 h ago (21/21 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1635549-22155 | 1635549 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 6.0 | last meaningful line 0.2 h ago (643/643 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 6.0 | last meaningful line 0.1 h ago (331/331 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-2787962-30877 | 2787962 | signoff | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-534273-15618 | 534273 | route | 5.4 | last meaningful line 0.1 h ago (331/331 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-559836-10559 | 559836 | session | 0.9 | last meaningful line 0.8 h ago (4305/4305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | so_2599513_pg_61723 | so_2599513_pg_61723 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | 6_report | 11.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (6548/6548 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6304/6304 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 4.0 | last meaningful line 0.2 h ago (1319/1379 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (1846/1852 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | pregrt_ff_hold | 1.4 | repair_TNS best 156251 last 156251 rows 190 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | pregrt_ff_hold | 1.4 | repair_TNS best 53620.7 last 53620.7 rows 449 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1003169 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 15.4 | last meaningful line 0.1 h ago (7979/7979 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 7.7 | repair_Remaining best 171609 last 171609 rows 379 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-glue-3818636 | glue | port_bind | 0.5 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (300/1307 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | hat_gate_before_FF | 7.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 1.179 last 1.586 rows 381 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-483941 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-551508 | sle_st_a_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-134627 | sle_stm_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2100709 | slw_fe_v1 | 3_3_place_gp | 1.1 | overflow best 0.2024 last 0.2024 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 8.7 | repair_TNS best 111275 last 111275 rows 1911 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-392184 | slw_st_a_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | eco2-fin-624971 | eco2-fin | 5_3_fillcell | 0.2 | last meaningful line 0.2 h ago (48/48 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | 5_2_route | 5.5 | last meaningful line 0.2 h ago (319/320 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-3422779-21578 | 3422779 | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (249/1259 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 20.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 6.9 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-845652-12053 | 845652 | scope | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 8.0 | drt_violations best 182170 last 182170 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 7.9 | drt_violations best 182808 last 182808 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 16.9 | last meaningful line 0.2 h ago (288/289 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 12.3 | repair_Viol best 3426 last 3426 rows 134 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair_grt | 14.7 | repair_Violations best 1082 last 1082 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-3264838 | hd_lep0N_h | 3_3_place_gp | 0.6 | overflow best 0.4065 last 0.4065 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-3350131 | hd_lep0N_w | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 6.7 | last meaningful line 1.0 h ago (318/1324 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | hat_gate_before_TT | 8.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 6.7 | drt_violations best 103706 last 103706 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 7.2 | last meaningful line 0.0 h ago (2271/2271 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | pregrt_ff_hold | 10.9 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5749/5749 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | hat_gate_before_FF | 12.4 | last meaningful line 0.2 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (11961/11961 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | eco2-base-3471223 | eco2-base | signoff | 4.8 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 1.9 | last meaningful line 1.5 h ago (90/90 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | otc-3696748-13768 | 3696748 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3697905-28121 | 3697905 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3709108-21585 | 3709108 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 7.3 | last meaningful line 0.5 h ago (286/287 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-3841342-32443 | 3841342 | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3853055-5090 | 3853055 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3696375_ff_65236 | so_3696375_ff_65236 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3696375_tt_65236 | so_3696375_tt_65236 | generate_abstract | 0.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 8.2 | drt_violations best 98604 last 98604 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | eco-guard-drt-16593 | eco-guard-drt | 5_2_route | 0.6 | last meaningful line 0.2 h ago (272/273 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 5.9 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (320/347 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_539952_ff_71344 | so_539952_ff_71344 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_539952_tt_71344 | so_539952_tt_71344 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_94983_pg_61636 | so_94983_pg_61636 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 30.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 12.1 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 11.8 | drt_violations best 2251 last 13534 rows 18 | before-window best 3946, window best 2251 | PROGRESS: drt_violations improved 43.0 % in window |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 7.0 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 63552 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 10.3 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 16.5 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 182460 < best completed total 398647 (in-ite |  |
| epyc10 | otc-3864290-31675 | 3864290 | eco | 0.6 | repair_TNS best 0 last 0 rows 321 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 12.3 | drt_violations best 77351 last 77351 rows 2 | before-window best 314981, window best 77351 | PROGRESS: drt_violations improved 75.4 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 12.1 | last meaningful line 0.1 h ago (3686/3686 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 16.4 | drt_violations best 40954 last 40954 rows 7 | before-window best 595832, window best 40954 | PROGRESS: drt_violations improved 93.1 % in window |  |
| epyc13 | otc-2462058-19629 | 2462058 | insert | 0.2 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 20.7 | drt_violations best 296411 last 296411 rows 7 | before-window best 311302, window best 296411 | PROGRESS: drt_violations improved 4.8 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 20.4 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | 5_1_grt | 6.4 | grt_hold_TNS best 14341.3 last 14341.3 rows 6 | before-window best 27715.1, window best 14341.3 | PROGRESS: grt_hold_TNS improved 48.3 % in window |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 6.4 | drt_violations best 9667 last 9667 rows 3 | before-window best 87795, window best 9667 | PROGRESS: drt_violations improved 89.0 % in window |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 4.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 63.6 | drt_violations best 103391 last 103391 rows 3 | before-window best 538865, window best 103391 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (7032/7032 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | tt_setup_repair_grt | 12.3 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 16.5 | last meaningful line 0.2 h ago (1959/1959 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 18.5 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 353915 < best completed total 363237 (in-ite |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 6.6 | repair_TNS best 18459.4 last 18459.4 rows 6 | before-window best 19475.8, window best 18459.4 | PROGRESS: repair_TNS improved 5.2 % in window |  |
| epyc9 | otc-138431-5961 | 138431 | grt | 7.1 | repair_TNS best 184577 last 184577 rows 10 | before-window best 192306, window best 184577 | PROGRESS: repair_TNS improved 4.0 % in window |  |
| epyc9 | otc-180610-11730 | 180610 | 5_2_route | 7.1 | last meaningful line 1.2 h ago (322/323 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 7.0 | last meaningful line 0.5 h ago (429/429 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3449356-1256 | 3449356 | eco | 0.4 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 7.2 | last meaningful line 0.4 h ago (331/331 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 22.5 | drt_violations best 2734 last 2734 rows 6 | before-window best 142073, window best 2734 | PROGRESS: drt_violations improved 98.1 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 12.2 | drt_violations best 503 last 503 rows 12 | before-window best 117649, window best 503 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 11.1 | last meaningful line 0.5 h ago (12902/12902 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 12.4 | drt_violations best 1 last 1 rows 47 | before-window best 96, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-STUCK': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 7, 'YOUNG': 140, 'NO-DATA': 26, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 33}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 22.1 | last meaningful line 20.1 h ago (56/525 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 7.7 | grt rounds 9 overflow 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:3517 -> 40:3646 -> 45:3620; best 3620 | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 9.5 | repair_Violations best 4278 last 4278 rows 22 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -491.39 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.4 | last meaningful line 11.0 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 11.0 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 7.6 | last meaningful line 7.0 h ago (156/216 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 14.5 | last meaningful line 12.5 h ago (56/509 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 19.2 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 8.0 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 6.1 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 6.8 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 5.1 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 7.1 | grt rounds 4 overflow 5:92906 -> 10:7546 -> 15:5773 -> 20:4936 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 2.3 | last meaningful line 0.1 h ago (1119/1119 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 1.8 | last meaningful line 0.0 h ago (1102/1102 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 1.5 | last meaningful line 0.0 h ago (775/775 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_2 | codex2-headdie-route-t17_2 | drt | 1.8 | last meaningful line 0.0 h ago (1028/1028 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_4 | codex2-headdie-route-t17_4 | drt | 0.1 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_8 | codex2-headdie-route-t17_8 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_16 | codex2-headdie-route-t18_16 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_8 | codex2-headdie-route-t19_8 | drt | 0.2 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_11 | codex2-headdie-route-t1_11 | drt | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_15 | codex2-headdie-route-t1_15 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-149925 | cbf_q00_s2 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4210/4210 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_1_grt | 2.0 | repair_Remaining best 68823 last 68823 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 4.1 | overflow best 0.2982 last 0.4584 rows 823 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-4169190 | serdes__t4 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.7045 last 0.7045 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3750247 | sle_fw_v1 | 3_3_place_gp | 1.4 | overflow best 0.2046 last 0.2046 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3499551 | sle_fw_v2 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 1.0 | last meaningful line 0.2 h ago (101/101 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (97/97 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (108/108 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 3_3_place_gp | 1.5 | overflow best 0.4626 last 0.4626 rows 18 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3199156 | slw_st_b_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_5_place_dp | 3.0 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | pregrt_ff_hold | 1.7 | repair_TNS best 12552.8 last 12552.8 rows 261 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 6.1 | last meaningful line 0.3 h ago (12069/12069 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-538572 | tt_ctlm | 3_3_place_gp | 0.8 | overflow best 0.0985 last 0.0985 rows 237 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 2.6 | last meaningful line 2.5 h ago (3/3 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 1.1 | last meaningful line 0.2 h ago (278/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 6.1 | last meaningful line 5.8 h ago (1269/1269 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc10 | otc-4050574-24693 | 4050574 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-4088474-11450 | 4088474 | fresh | 1.3 | last meaningful line 1.0 h ago (130/130 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-4121152-26009 | 4121152 | macros_only_7 | 1.2 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 1.2 | last meaningful line 0.3 h ago (284/284 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | angry_haslett | angry_haslett | pad | 0.0 | repair_Violations best 42 last 82 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-3595758 | cbx_q10 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3581382 | cbx_q10 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_h-2213453 | hd_lep0N_h | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 3_2_place_iop | 0.9 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-native59-3181641 | native59 | 2_1_floorplan | 0.7 | repair_Viol best 18443 last 18443 rows 787 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-ot_s81_bftile__t1-3838110 | ot_s81_bftile__t1 | 4_2_tapbal_grt | 0.1 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | 4_2_tapbal_grt | 0.1 | last meaningful line 0.0 h ago (59/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3545127 | sle_fw_v1 | 2_1_floorplan | 0.4 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3187451 | sle_hc0 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3418993 | slw_fw_v3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3181372 | slw_st_a_v1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_1 | 1.4 | last meaningful line 0.3 h ago (791/791 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_1 | 1.4 | last meaningful line 0.3 h ago (791/791 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_1 | 1.4 | last meaningful line 0.3 h ago (791/791 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_1 | 1.4 | last meaningful line 0.3 h ago (791/791 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2005890-7841 | 2005890 | w_1 | 1.4 | last meaningful line 0.3 h ago (791/791 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2052869-32277 | 2052869 | 5_3_fillcell | 1.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2170666-31977 | 2170666 | final_checks.sha256 | 1.3 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2526765-10471 | 2526765 | kit_mount | 1.1 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2670556-11555 | 2670556 | deck_pin | 1.0 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | deck_pin | 1.0 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | deck_pin | 1.0 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (301/1351 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2824993-26034 | 2824993 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2826504-16622 | 2826504 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-2916774-18637 | 2916774 | deck_pin | 0.9 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2983441-26699 | 2983441 | route | 0.8 | last meaningful line 0.2 h ago (213/213 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2996542-27765 | 2996542 | route | 0.8 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 0.8 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3347765-31214 | 3347765 | 5_1_grt | 0.5 | last meaningful line 0.3 h ago (186/190 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3487642-27434 | 3487642 | route-finish | 0.4 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3521957-21624 | 3521957 | parent_only_0 | 0.4 | last meaningful line -0.0 h ago (1241/1241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3656926-30776 | 3656926 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3658156-3201 | 3658156 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3806604-6884 | 3806604 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-3944746-17453 | 3944746 | 6_report | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3944747-22055 | 3944747 | 6_report | 0.1 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3967795-21482 | 3967795 | route | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-4010878-6730 | 4010878 | cut | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4030619-24953 | 4030619 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | detail-admission | 1.4 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_3 | codex2-headdie-route-t19_3 | drt | 1.3 | last meaningful line 0.0 h ago (1136/1136 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_22 | codex2-headdie-route-t21_22 | drt | 0.2 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_26 | codex2-headdie-route-t21_26 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_5 | codex2-headdie-route-t21_5 | drt | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6720/6720 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.8 | last meaningful line 0.2 h ago (8989/8989 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.7 | overflow best 0.6437 last 0.7754 rows 42 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 13.2 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 6.5 | drt_violations best 11888 last 11888 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 3_3_place_gp | 1.3 | overflow best 0.775 last 0.8493 rows 26 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 3_3_place_gp | 1.2 | overflow best 0.7675 last 0.8932 rows 26 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-kit-2185315 | kit | pregrt_ff_hold | 17.4 | last meaningful line 0.2 h ago (2108/2108 lines) | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t12-2122736 | serdes__t12 | 3_3_place_gp | 1.1 | overflow best 0.4064 last 0.4569 rows 99 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-4093804 | slw_fw_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9988 last 0.9988 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (6910/6910 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1635549-22155 | 1635549 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_3_fillcell | 13.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2599513_pg_61723 | so_2599513_pg_61723 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | abstract_exact | 11.9 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-1374801 | cbf_q00 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6646/6646 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | tt_setup_repair | 1.6 | repair_TNS best 143220 last 143220 rows 373 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (7017/7017 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (2022/2028 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 4.3 | last meaningful line 0.2 h ago (1846/1885 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 5.1 | last meaningful line 0.0 h ago (1717/1717 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1003169 | col_h9_r2__t1 | 3_3_place_gp | 0.8 | overflow best 0.4848 last 0.4929 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 16.1 | last meaningful line 0.3 h ago (8033/8033 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 8.5 | repair_Viol best 775 last 775 rows 15 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-glue-3818636 | glue | 3_3_place_gp | 1.3 | overflow best 0.6345 last 0.6345 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (1857/1857 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_spine_h10r2l1__t1-2205249 | ot_s81_spine_h10r2l1__t1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 8.2 | last meaningful line 0.5 h ago (285/1292 lines) | YOUNG: evidence 0.7 h < 6 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (94/94 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1214655 | sle_st_a_v1 | 3_3_place_gp | 0.7 | overflow best 0.3767 last 0.3767 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2100709 | slw_fe_v1 | 3_5_place_dp | 1.9 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (7143/7143 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | hat_gate_before_FF | 13.1 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (522/522 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | eco2-fin-624971 | eco2-fin | 6_report | 1.0 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 6.2 | last meaningful line 0.2 h ago (374/374 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | otc-1834046-27678 | 1834046 | 5_2_route | 0.4 | drt_violations best 302 last 302 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 21.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (292/293 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | svc-arrival-fable-bind23 | svc-arrival-fable-bind23 | cl99efd374__pv7a8a5452.cur | 0.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 8.7 | drt_violations best 182170 last 182170 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 8.7 | drt_violations best 55445 last 55445 rows 2 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 17.7 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 13.1 | last meaningful line 0.0 h ago (7882/7883 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | hat_gate_before_TT | 15.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 7.4 | last meaningful line 1.8 h ago (318/1326 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 9.7 | last meaningful line 0.2 h ago (280/1284 lines) | YOUNG: evidence 0.6 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 7.5 | drt_violations best 103706 last 103706 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | tt_setup_repair_grt | 16.1 | repair_Violations best 2344 last 2344 rows 17 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | pregrt_ff_hold | 11.7 | repair_TNS best 102514 last 102514 rows 1680 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | tt_setup_repair | 0.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 13.2 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.7 h < 6 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (12059/12059 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 2.7 | last meaningful line 2.3 h ago (90/90 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-358721-6667 | 358721 | route | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3709108-21585 | 3709108 | generate_abstract | 0.9 | last meaningful line 0.8 h ago (82/82 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 8.0 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | peaceful_goldstine | peaceful_goldstine | 5_2_route | 0.2 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_150196_ff_25764 | so_150196_ff_25764 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_150196_tt_25764 | so_150196_tt_25764 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_293168_ff_61366 | so_293168_ff_61366 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_293168_tt_61366 | so_293168_tt_61366 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 8.9 | drt_violations best 15383 last 15383 rows 4 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | eco-guard-drt-16593 | eco-guard-drt | 5_2_route | 1.3 | last meaningful line 0.1 h ago (286/287 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 6.7 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_2_route | 1.4 | last meaningful line 0.1 h ago (270/271 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_539952_pg_71344 | so_539952_pg_71344 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 31.0 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 12.9 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 12.5 | drt_violations best 2251 last 13534 rows 18 | before-window best 3148, window best 2251 | PROGRESS: drt_violations improved 28.5 % in window |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 7.8 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 54067 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 11.0 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 6.7 | last meaningful line 5.8 h ago (1269/1269 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 17.2 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 13.0 | drt_violations best 51788 last 51788 rows 3 | before-window best 314981, window best 51788 | PROGRESS: drt_violations improved 83.6 % in window |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 8.0 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 13.1 | last meaningful line 0.1 h ago (3740/3740 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 17.4 | drt_violations best 38489 last 38489 rows 8 | before-window best 595832, window best 38489 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 21.4 | drt_violations best 296411 last 296411 rows 7 | before-window best 311302, window best 296411 | PROGRESS: drt_violations improved 4.8 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 21.1 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 7.2 | last meaningful line 0.2 h ago (2530/2530 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2577162-22337 | 2577162 | 5_2_route | 6.8 | drt_violations best 59292 last 59292 rows 2 | before-window best 216361, window best 59292 | PROGRESS: drt_violations improved 72.6 % in window |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 6.8 | last meaningful line 0.2 h ago (339/339 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-534273-15618 | 534273 | route | 6.2 | last meaningful line 0.2 h ago (337/337 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | pregrt_ff_hold | 2.1 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_1_grt | 2.2 | grt_overflow best 0 last 1 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_1_grt | 2.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 64.4 | drt_violations best 103391 last 103391 rows 3 | before-window best 538865, window best 103391 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_1_grt | 2.1 | grt_overflow best 0 last 14 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 17.3 | last meaningful line 0.2 h ago (2012/2012 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-1433455-10307 | 1433455 | eco | 0.6 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 19.2 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 330830 < best completed total 363237 (in-ite |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | tt_setup_repair_grt | 7.9 | last meaningful line 0.0 h ago (721/721 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 7.4 | repair_TNS best 15745.5 last 15745.5 rows 9 | before-window best 17186.8, window best 15745.5 | PROGRESS: repair_TNS improved 8.4 % in window |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 7.8 | grt_hold_TNS best 176674 last 176674 rows 7 | before-window best 225767, window best 176674 | PROGRESS: grt_hold_TNS improved 21.7 % in window |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 7.8 | last meaningful line 0.3 h ago (378/378 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 7.7 | last meaningful line 0.2 h ago (433/433 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3449356-1256 | 3449356 | eco | 1.2 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 8.0 | last meaningful line 0.4 h ago (335/335 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 23.3 | drt_violations best 1394 last 1394 rows 10 | before-window best 142073, window best 1394 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 13.0 | drt_violations best 0 last 0 rows 20 | PROGRESS: drt_violations reached 0 |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 11.9 | last meaningful line 0.1 h ago (13385/13385 lines) | PROGRESS: log still growing |  |

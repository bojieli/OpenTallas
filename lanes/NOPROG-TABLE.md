# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 03:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 11, 'YOUNG': 139, 'NO-DATA': 25, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 27}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 22.8 | last meaningful line 20.3 h ago (56/525 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc10 | otc-3273970-31840 | 3273970 | run | 6.8 | last meaningful line 6.5 h ago (1269/1269 lines) | NO-PROGRESS: no new non-iteration log line for 6.5 h | REPORT-ONLY: lane-own kit (CODEX2-COLREP decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.2 | last meaningful line 11.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 8.3 | last meaningful line 7.8 h ago (156/219 lines) | NO-PROGRESS: no new non-iteration log line for 7.8 h | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 15.2 | last meaningful line 13.3 h ago (56/511 lines) | NO-PROGRESS: no new non-iteration log line for 13.3 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 9.7 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 19.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 8.5 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 6.8 | grt rounds 4 overflow 5:9524 -> 10:7589 -> 15:6894 -> 20:6336 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 7.5 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 8.5 | grt rounds 10 overflow 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 -> 50:3553 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 8.9 | grt rounds 2 overflow 5:17523 -> 10:14982 | GRT-LABEL: DESIGN-FAIL: overflow 14982 at round 10 > 1000 |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | 5_1_grt | 13.8 | grt rounds 2 overflow 5:17661 -> 10:7249 | GRT-LABEL: DESIGN-FAIL: overflow 7249 at round 10 > 1000 |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | 5_1_grt | 16.2 | grt rounds 2 overflow 5:26206 -> 10:6417 | GRT-LABEL: DESIGN-FAIL: overflow 6417 at round 10 > 1000 |  |
| epyc9 | dpkit-sle_su_c-308405 | sle_su_c | 5_1_grt | 0.8 | grt rounds 2 overflow 5:16617 -> 10:10065 | GRT-LABEL: DESIGN-FAIL: overflow 10065 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 7.9 | grt rounds 4 overflow 5:92906 -> 10:7546 -> 15:5773 -> 20:4936 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 2.5 | last meaningful line 0.0 h ago (1500/1500 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 2.3 | last meaningful line 0.0 h ago (1053/1053 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_2 | codex2-headdie-route-t18_2 | drt | 0.7 | last meaningful line 0.0 h ago (936/936 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_22 | codex2-headdie-route-t18_22 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_27 | codex2-headdie-route-t18_27 | drt | 0.0 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_3 | codex2-headdie-route-t18_3 | drt | 0.5 | last meaningful line 0.0 h ago (544/544 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_15 | codex2-headdie-route-t19_15 | drt | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_19 | codex2-headdie-route-t19_19 | drt | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_22 | codex2-headdie-route-t1_22 | drt | 0.5 | last meaningful line 0.0 h ago (912/912 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t1_8 | codex2-headdie-route-t1_8 | drt | 0.3 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_15 | codex2-headdie-route-t20_15 | drt | 0.1 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t20_19 | codex2-headdie-route-t20_19 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (4660/4660 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_2_route | 2.8 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_5_place_dp | 4.8 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-4169190 | serdes__t4 | 3_3_place_gp | 2.0 | overflow best 0.1686 last 0.1993 rows 127 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3750247 | sle_fw_v1 | 3_5_place_dp | 2.2 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (109/109 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (113/113 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 3_5_place_dp | 2.3 | last meaningful line 0.1 h ago (126/126 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (162/162 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (282/1290 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 3.4 | last meaningful line 3.3 h ago (3/3 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 1.9 | last meaningful line 0.5 h ago (281/282 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | otc-1908802-823 | 1908802 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-4088474-11450 | 4088474 | fresh | 2.0 | last meaningful line 1.8 h ago (130/130 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | otc-4121152-26009 | 4121152 | shorts | 2.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-67998-29109 | 67998 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 1.9 | last meaningful line 1.0 h ago (285/286 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 6_1_fill | 8.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551-3595758 | cbx_q10 | 3_3_place_gp | 0.8 | overflow best 0.0952 last 0.0952 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3581382 | cbx_q10 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_h-2213453 | hd_lep0N_h | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (7061/7061 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 3_3_place_gp | 1.4 | overflow best 0.456 last 0.456 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | dpkit-native59-3181641 | native59 | 3_3_place_gp | 1.2 | last meaningful line -0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_bftile__t1-3838110 | ot_s81_bftile__t1 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81_spine_h10r2__t1-3838188 | ot_s81_spine_h10r2__t1 | pregrt_ff_hold | 0.6 | repair_TNS best 4441.38 last 4441.38 rows 362 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-3545127 | sle_fw_v1 | 3_3_place_gp | 0.9 | overflow best 0.3998 last 0.4047 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3187451 | sle_hc0 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3418993 | slw_fw_v3 | 3_3_place_gp | 1.0 | overflow best 0.1956 last 0.1956 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 2.4 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | nostalgic_ellis | nostalgic_ellis | global | 0.5 | last meaningful line 0.3 h ago (156/207 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_0 | 1.9 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_0 | 1.9 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_0 | 1.9 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_0 | 1.9 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2005890-7841 | 2005890 | w_0 | 1.9 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-2052869-32277 | 2052869 | 6_report | 1.9 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-206831-25357 | 206831 | route-finish | 0.2 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2170666-31977 | 2170666 | final_checks.sha256 | 1.8 | last meaningful line 1.3 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2526765-10471 | 2526765 | kit_mount | 1.6 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-2670556-11555 | 2670556 | macros_only.clip | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-2711813-6505 | 2711813 | deck_pin | 1.5 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2720543-1930 | 2720543 | deck_pin | 1.5 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_1_grt | 1.5 | grt_overflow best 16 last 16 rows 2 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-2916774-18637 | 2916774 | deck_pin | 1.4 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2983441-26699 | 2983441 | route | 1.3 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2996542-27765 | 2996542 | route | 1.3 | last meaningful line 0.3 h ago (266/266 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 6_report | 1.3 | last meaningful line 0.4 h ago (131/131 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3347765-31214 | 3347765 | 5_1_grt | 1.0 | last meaningful line 0.8 h ago (186/194 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-341677-17469 | 341677 | route | 0.0 | last meaningful line 0.0 h ago (1051/1051 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3487642-27434 | 3487642 | route-finish | 0.9 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3944746-17453 | 3944746 | 6_report | 0.6 | last meaningful line 0.4 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3944747-22055 | 3944747 | 6_report | 0.6 | last meaningful line 0.4 h ago (131/131 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3967795-21482 | 3967795 | route | 0.6 | last meaningful line 0.2 h ago (191/191 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-4050847-4192 | 4050847 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-4060028-6500 | 4060028 | cor_g | 0.5 | last meaningful line 0.3 h ago (156/222 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-77526-26025 | 77526 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-87082-32644 | 87082 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | 5_2_route | 1.9 | drt_violations best 21149 last 21149 rows 3 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | upbeat_jones | upbeat_jones | 5_2_route | 0.5 | drt_violations best 24073 last 24073 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | codex2-headdie-route-t21_26 | codex2-headdie-route-t21_26 | drt | 0.8 | last meaningful line 0.0 h ago (763/763 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_2 | codex2-headdie-route-t22_2 | drt | 0.5 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_3 | codex2-headdie-route-t22_3 | drt | 0.3 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t22_7 | codex2-headdie-route-t22_7 | drt | 0.2 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.6 | last meaningful line 0.3 h ago (9113/9113 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 13.9 | last meaningful line 0.5 h ago (293/1297 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | abstract_exact | 7.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_etile__t2-2744042 | ot_s81_etile__t2 | 4_2_tapbal_grt | 0.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-4093804 | slw_fw_v1 | 3_4_place_resized | 1.1 | repair_Remaining best 106646 last 106646 rows 192 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (275/277 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvpch-ss2-1750648 | kvpch-ss2 | signoff_bind | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-1635549-22155 | 1635549 | signoff_bind | 2.0 |  | NO-DATA: empty log |  |
| epyc7 | otc-1760977-6372 | 1760977 | 6_report | 13.9 | last meaningful line 0.5 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-770589-21176 | 770589 | 6_report | 0.8 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_1760238_ff_48596 | so_1760238_ff_48596 | signoff_bind | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | so_1760238_tt_48596 | so_1760238_tt_48596 | signoff_bind | 0.5 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-KIT-2840920 | KIT | abstract_exact | 12.6 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-1374801 | cbf_q00 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (7281/7281 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01-3494675 | cbf_q01 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9008 last 0.9008 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbf_q01_s2-3500399 | cbf_q01_s2 | 3_2_place_iop | 0.4 | last meaningful line -0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q11-3490731 | cbf_q11 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2932 last 0.2932 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-3721053 | cbn_q00 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9569 last 0.9569 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (284/1293 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-3453631 | cbn_q00 | 3_3_place_gp | 0.5 | last meaningful line -0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7197/7197 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | tt_setup_repair_grt | 5.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | hat_gate_before_FF | 5.1 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1866/1898 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1794/1833 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | hat_gate_after_TT | 5.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 9.2 | repair_Violations best 6023 last 6023 rows 63 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-glue-3818636 | glue | 3_5_place_dp | 2.0 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 4.7 | grt_hold_TNS best 7491 last 7491 rows 4 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81_spine_h10r2l1__t1-2205249 | ot_s81_spine_h10r2l1__t1 | pregrt_ff_hold | 1.0 | repair_TNS best 82474.5 last 82474.5 rows 58 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-4129094 | sle_st_a_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (1430/1430 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1770/1803 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-153199 | slw_fe_v1 | postplace_setup | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-4096285 | slw_fe_v2 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | pregrt_ff_hold | 10.2 | repair_TNS best 1.51424e+06 last 1.51424e+06 rows 349 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (7234/7234 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 4.8 | last meaningful line 0.3 h ago (7234/7234 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc8 | dsdvpg-jogmx-3426821 | dsdvpg-jogmx | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.2 h ago (96/96 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1834046-27678 | 1834046 | quick-independent | 1.2 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-232440-10981 | 232440 | clk_freeze_post | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 22.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 8.4 | last meaningful line 0.3 h ago (298/299 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-4145913-31217 | 4145913 | combo | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-54597-31315 | 54597 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | phscan-241498 | phscan | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 9.5 | drt_violations best 182170 last 182170 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 18.4 | last meaningful line 0.1 h ago (300/301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 13.8 | last meaningful line 0.1 h ago (8019/8019 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (7805/7805 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 8.2 | last meaningful line 2.5 h ago (318/1328 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_bftile__t1-763136 | ot_s81_bftile__t1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1402/1402 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 10.4 | last meaningful line 0.1 h ago (1816/1830 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 8.2 | drt_violations best 21181 last 21181 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | hat_gate_before_TT | 16.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 8.7 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (1896/1896 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 13.9 | last meaningful line 0.3 h ago (304/1311 lines) | YOUNG: evidence 1.4 h < 6 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 3.4 | last meaningful line 0.1 h ago (12168/12168 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 3.4 | last meaningful line 3.0 h ago (90/90 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | otc-3709108-21585 | 3709108 | generate_abstract | 1.7 | last meaningful line 1.5 h ago (82/82 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 8.8 | last meaningful line 0.5 h ago (294/295 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | peaceful_goldstine | peaceful_goldstine | detail-admission | 1.0 | last meaningful line 0.1 h ago (264/264 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | so_1089734_ff_2364 | so_1089734_ff_2364 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1089734_tt_2364 | so_1089734_tt_2364 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_577229_pg_73368 | so_577229_pg_73368 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 9.7 | drt_violations best 13003 last 13003 rows 8 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | eco-guard-drt-16593 | eco-guard-drt | 5_2_route | 2.1 | drt_violations best 1060 last 1060 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 7.4 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2093343-9648 | 2093343 | 5_1_grt | 12.6 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2214349-4567 | 2214349 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_2_route | 2.1 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 31.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 13.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 13.3 | drt_violations best 2251 last 13534 rows 18 | before-window best 2968, window best 2251 | PROGRESS: drt_violations improved 24.2 % in window |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (12412/12413 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 8.5 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 43864 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 11.8 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 18.0 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 13.8 | drt_violations best 51788 last 51788 rows 3 | before-window best 314981, window best 51788 | PROGRESS: drt_violations improved 83.6 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 13.6 | last meaningful line 0.1 h ago (3746/3746 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 17.9 | drt_violations best 35547 last 35547 rows 9 | before-window best 595832, window best 35547 | PROGRESS: drt_violations improved 94.0 % in window |  |
| epyc7 | dpkit-kit-2185315 | kit | 5_1_grt | 18.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 22.2 | drt_violations best 296411 last 296411 rows 7 | before-window best 311302, window best 296411 | PROGRESS: drt_violations improved 4.8 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 21.9 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | 5_1_grt | 7.9 | grt_hold_TNS best 11003.1 last 11003.1 rows 8 | before-window best 27715.1, window best 11003.1 | PROGRESS: grt_hold_TNS improved 60.3 % in window |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 7.5 | last meaningful line 0.0 h ago (715/715 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 65.1 | drt_violations best 18221 last 18221 rows 4 | before-window best 538865, window best 18221 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 16.9 | last meaningful line 0.3 h ago (8087/8087 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | tt_setup_repair_grt | 5.8 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | 5_1_grt | 5.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 18.0 | last meaningful line 0.1 h ago (2069/2069 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 7.0 | last meaningful line 0.1 h ago (378/378 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 9.4 | drt_violations best 38199 last 38199 rows 3 | before-window best 182808, window best 38199 | PROGRESS: drt_violations improved 79.1 % in window |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 20.0 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 320805 < best completed total 363237 (in-ite |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | pregrt_ff_hold | 12.4 | repair_TNS best 0 last 0 rows 3550 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 8.1 | repair_TNS best 13291.2 last 13291.2 rows 12 | before-window best 15043, window best 13291.2 | PROGRESS: repair_TNS improved 11.6 % in window |  |
| epyc9 | otc-138431-5961 | 138431 | 5_1_grt | 8.6 | grt_hold_TNS best 170074 last 170074 rows 8 | before-window best 225767, window best 170074 | PROGRESS: grt_hold_TNS improved 24.7 % in window |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 8.5 | last meaningful line 0.6 h ago (435/435 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 24.0 | drt_violations best 275 last 275 rows 14 | before-window best 142073, window best 275 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | abstract_exact | 13.7 | last meaningful line 3.5 h ago (4/4 lines) | PROGRESS: log still growing |  |

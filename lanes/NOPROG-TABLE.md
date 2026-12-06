# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 02:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-STUCK': 1, 'GRT-LABEL': 9, 'YOUNG': 142, 'NO-DATA': 28, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 28, 'END-EARLY': 1}. Hosts without report: ['intel1', 'epyc2'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-hd_lep0N_h-2228881 | hd_lep0N_h | 4_2_tapbal_grt | 21.8 | last meaningful line 20.1 h ago (56/524 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (HEAD-CTL-SHIFT decides; |
| epyc8 | codex2-colrep-route-3642603 | codex2-colrep-route | 5_1_grt | 7.5 | grt rounds 9 overflow 20:3386 -> 25:4028 -> 30:3705 -> 35:3517 -> 40:3646 -> 45:3620 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:3517 -> 40:3646 -> 45:3620; best 3620 | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1-3612444 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 13.2 | last meaningful line 10.8 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (CODEX-AJ decides; never |
| epyc8 | sad_brattain | sad_brattain | global | 7.3 | last meaningful line 6.8 h ago (156/215 lines) | NO-PROGRESS: no new non-iteration log line for 6.8 h | REPORT-ONLY: lane-own kit (CODEX2-KVEVEN decides;  |
| epyc9 | dpkit-hd_lep0N_h-3744004 | hd_lep0N_h | 4_2_tapbal_grt | 14.2 | last meaningful line 12.3 h ago (56/507 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (HEAD-PDN decides; never |
| epyc9 | otc-1013242-1038 | 1013242 | native2 | 7.1 | repair_TNS best 17186.8 last 17186.8 rows 1 | before-window best 17186.8, window best 17186.8 | NO-PROGRESS: repair_TNS best 17186.8 vs 17186.8 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX2-QCSUC decides; n |
| epyc9 | otc-138431-5961 | 138431 | grt | 7.6 | repair_TNS best 180997 last 180997 rows 4 | before-window best 183509, window best 180997 | NO-PROGRESS: repair_TNS best 180997 vs 183509 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX2-QCSUC decides; n |
| epyc10 | dpkit-cbf_q00_s2-4087429 | cbf_q00_s2 | 5_1_grt | 8.7 | grt rounds 2 overflow 5:103870 -> 10:54283 | GRT-LABEL: DESIGN-FAIL: overflow 54283 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pv_v3e-2491716 | kv3_pv_v3e | 5_1_grt | 18.7 | grt rounds 2 overflow 5:82104 -> 10:52958 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-2733636-28297 | 2733636 | 5_1_grt | 0.5 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | otc-827348-9322 | 827348 | 5_1_grt | 7.5 | grt rounds 5 overflow 5:22647 -> 10:9041 -> 15:7362 -> 20:6433 -> 25:5966 | GRT-LABEL: DESIGN-FAIL: overflow 9041 at round 10 > 1000 |  |
| epyc7 | otc-953264-8129 | 953264 | 5_1_grt | 5.8 | grt rounds 3 overflow 5:9524 -> 10:7589 -> 15:6894 | GRT-LABEL: DESIGN-FAIL: overflow 7589 at round 10 > 1000 |  |
| epyc8 | codex2-colrep-route-2689484 | codex2-colrep-route | 5_1_grt | 6.5 | grt rounds 10 overflow 25:2272 -> 30:1811 -> 35:1719 -> 40:1853 -> 45:1830 -> 50:1703 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_hgi-2442308 | kv3_hgi | 5_1_grt | 4.8 | grt rounds 2 overflow 5:24191 -> 10:18244 | GRT-LABEL: DESIGN-FAIL: overflow 18244 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-1916786 | ot_s81sl_leaf__t53 | 5_1_grt | 7.9 | grt rounds 2 overflow 5:28606 -> 10:14143 | GRT-LABEL: DESIGN-FAIL: overflow 14143 at round 10 > 1000 |  |
| epyc9 | otc-1403277-29046 | 1403277 | 5_1_grt | 6.9 | grt rounds 3 overflow 5:92906 -> 10:7546 -> 15:5773 | GRT-LABEL: DESIGN-FAIL: overflow 7546 at round 10 > 1000 |  |
| epyc10 | codex2-headdie-route-t16_1 | codex2-headdie-route-t16_1 | drt | 2.0 | last meaningful line 0.0 h ago (853/853 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t16_2 | codex2-headdie-route-t16_2 | drt | 1.5 | last meaningful line 0.0 h ago (943/943 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_1 | codex2-headdie-route-t17_1 | drt | 1.3 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_2 | codex2-headdie-route-t17_2 | drt | 1.6 | last meaningful line 0.0 h ago (770/770 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_20 | codex2-headdie-route-t17_20 | drt | 0.3 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_24 | codex2-headdie-route-t17_24 | drt | 0.2 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_5 | codex2-headdie-route-t17_5 | drt | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t17_9 | codex2-headdie-route-t17_9 | drt | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t18_12 | codex2-headdie-route-t18_12 | drt | 0.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_17 | codex2-headdie-route-t19_17 | drt | 0.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_20 | codex2-headdie-route-t19_20 | drt | 0.1 | last meaningful line 0.0 h ago (267/267 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | codex2-headdie-route-t19_24 | codex2-headdie-route-t19_24 | drt | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00_s2-149925 | cbf_q00_s2 | 3_3_place_gp | 0.9 | overflow best 0.1408 last 0.1408 rows 38 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (3944/3944 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-2924117 | coll_ft | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-763216 | ot_s81sl_leaf__t60 | 3_3_place_gp | 3.8 | overflow best 0.2982 last 0.4156 rows 768 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t4-4169190 | serdes__t4 | 3_1_place_gp_skip_io | 1.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3750247 | sle_fw_v1 | 3_3_place_gp | 1.2 | overflow best 0.4231 last 0.4231 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_fw_v2__cl69f5e854-3499551 | sle_fw_v2 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-334436 | sle_hc0 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (99/99 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-4179724 | sle_hc0 | 4_1_cts | 1.0 | last meaningful line 0.2 h ago (95/95 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4186167 | sle_hc0 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3585182 | sle_hc2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (106/106 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-3585187 | sle_su_c | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3199156 | slw_st_b_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-2125763 | slw_su_c | 3_5_place_dp | 2.6 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-1961070 | slw_su_c | 3_5_place_dp | 2.7 | last meaningful line 0.1 h ago (128/128 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__cla2a78701-3210236 | slw_su_l1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (5794/5794 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-spread_wide_vb-3198057 | spread_wide_vb | 4_1_cts | 5.9 | last meaningful line 0.1 h ago (12069/12069 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-538572 | tt_ctlm | 3_3_place_gp | 0.6 | overflow best 0.3001 last 0.4593 rows 85 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | eco2-base-2402561 | eco2-base | signoff | 2.4 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | eco2-base-3071784 | eco2-base | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | eco2-base-652083 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-137833-5466 | 137833 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3273970-31840 | 3273970 | run | 5.8 | last meaningful line 5.5 h ago (1269/1269 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | otc-4050574-24693 | 4050574 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4088474-11450 | 4088474 | fresh | 1.0 | last meaningful line 0.8 h ago (130/130 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-4121152-26009 | 4121152 | macros_only_2 | 1.0 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-67998-29109 | 67998 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (284/284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-770746 | cbn_q11 | 5_2_route | 7.5 | drt_violations best 8772 last 8772 rows 3 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_h-2213453 | hd_lep0N_h | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kit-2911164 | kit | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9587 last 0.9587 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-native59-3181641 | native59 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3187451 | sle_hc0 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3181372 | slw_st_a_v1 | 2_1_floorplan | 0.1 | repair_Viol best 2328 last 2328 rows 178 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slw_st_a_v2__cl9f076a5c-2699837 | slw_st_a_v2 | 3_3_place_gp | 0.5 | overflow best 0.5375 last 0.5375 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | eco2-base-1542188 | eco2-base | signoff | 1.4 | last meaningful line 1.3 h ago (2/2 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | eco2-base-515263 | eco2-base | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1671171-4158 | 1671171 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1961409-14879 | 1961409 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1987797-7989 | 1987797 | signoff-measure | 0.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2002763-18595 | 2002763 | w_1 | 0.9 | last meaningful line 0.3 h ago (776/776 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2003592-27034 | 2003592 | w_1 | 0.9 | last meaningful line 0.3 h ago (776/776 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2004443-6386 | 2004443 | w_1 | 0.9 | last meaningful line 0.3 h ago (776/776 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2005161-6813 | 2005161 | w_1 | 0.9 | last meaningful line 0.3 h ago (776/776 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2005890-7841 | 2005890 | w_1 | 0.9 | last meaningful line 0.3 h ago (776/776 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2021941-625 | 2021941 | signoff | 0.9 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2052869-32277 | 2052869 | route-finish | 0.9 | last meaningful line 0.1 h ago (312/312 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2078622-14051 | 2078622 | shorts | 0.9 |  | NO-DATA: empty log |  |
| epyc13 | otc-2101687-28887 | 2101687 | 5_2_route | 0.9 | drt_violations best 208 last 208 rows 2 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | otc-2170666-31977 | 2170666 | final_checks.sha256 | 0.8 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2351358-26278 | 2351358 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-2526765-10471 | 2526765 | kit_mount | 0.6 | last meaningful line 0.3 h ago (83/83 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2670556-11555 | 2670556 | merged.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-2683962-16167 | 2683962 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2711813-6505 | 2711813 | merged.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-2720543-1930 | 2720543 | deck_pin | 0.5 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2824993-26034 | 2824993 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2826504-16622 | 2826504 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2827405-4866 | 2827405 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2916774-18637 | 2916774 | parent | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2983441-26699 | 2983441 | route | 0.3 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2996542-27765 | 2996542 | before.client | 0.3 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3012786-22619 | 3012786 | 5_3_fillcell | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3025291-28616 | 3025291 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3056205-4243 | 3056205 | grt | 0.2 | last meaningful line 0.1 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3076599-7040 | 3076599 | cor_g | 0.2 | last meaningful line 0.0 h ago (156/177 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3343988-24769 | 3343988 | local_kit | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3347765-31214 | 3347765 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3359788-20187 | 3359788 | route | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | pensive_visvesvaraya | pensive_visvesvaraya | monitor | 0.9 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | stoic_williamson | stoic_williamson | global | 0.3 | last meaningful line 0.0 h ago (156/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t19_3 | codex2-headdie-route-t19_3 | drt | 1.0 | last meaningful line 0.0 h ago (876/876 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t20_25 | codex2-headdie-route-t20_25 | drt | 0.5 | last meaningful line 0.0 h ago (1083/1083 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_15 | codex2-headdie-route-t21_15 | drt | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex2-headdie-route-t21_19 | codex2-headdie-route-t21_19 | drt | 0.1 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-2362780 | cbf_q00 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6371/6371 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2232107 | dsdv_slice_c1x_C__t9 | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (8941/8941 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-2676067 | dsdv_slice_c1x_C__t9 | 3_3_place_gp | 3.4 | last meaningful line 0.2 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1620068 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 12.9 | last meaningful line 0.0 h ago (170/170 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_end-3539306 | hd_spn_end | 5_2_route | 6.2 | drt_violations best 11888 last 11888 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1505622 | kit | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (239/239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-1672749 | kit | 3_3_place_gp | 1.0 | last meaningful line 0.2 h ago (239/239 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kit-2185315 | kit | pregrt_ff_hold | 17.1 | repair_TNS best 6.621 last 6.621 rows 989 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc7 | dpkit-serdes__t12-2122736 | serdes__t12 | 3_3_place_gp | 0.8 | overflow best 0.8644 last 0.8644 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-4093804 | slw_fw_v1 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-2720124 | slw_st_a_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6871/6871 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1635549-22155 | 1635549 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2577162-22337 | 2577162 | replay-legal-launch | 6.5 | last meaningful line 0.3 h ago (647/647 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| epyc7 | otc-3752737-30790 | 3752737 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-534273-15618 | 534273 | route | 5.9 | last meaningful line 0.1 h ago (335/335 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | so_165100_pg_57172 | so_165100_pg_57172 | signoff_20261206_095834_1060927 | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | so_2599513_pg_61723 | so_2599513_pg_61723 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-KIT-2840920 | KIT | abstract_exact | 11.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00__cl1b5a6458-1374801 | cbf_q00 | 4_1_cts | 0.4 | last meaningful line -0.0 h ago (6503/6503 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2714866 | cbn_q00 | tt_setup_repair | 1.4 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-1438311 | cbn_q01 | 4_1_cts | 0.3 | last meaningful line -0.0 h ago (2308/2308 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cldd6ea846-3263675 | cbn_q01 | 5_1_grt | 4.5 | last meaningful line 0.0 h ago (1945/1945 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl5cc92dfe-257367 | cbn_q11 | 5_1_grt | 4.1 | last meaningful line 0.5 h ago (1846/1879 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-1404005 | cbx_q10 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1003169 | col_h9_r2__t1 | 3_1_place_gp_skip_io | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1583744 | dsdv_slice_c1x_C__t3 | 4_1_cts | 15.9 | last meaningful line 0.2 h ago (8033/8033 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1266645 | dsdv_slice_lepw_mu_C__t1 | tt_setup_repair | 8.2 | repair_TNS best 12969.6 last 12969.6 rows 767 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-glue-3818636 | glue | 3_1_place_gp_skip_io | 1.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_serdes-1351311 | hd_serdes | 5_1_grt | 3.7 | last meaningful line 0.3 h ago (1332/1792 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-240674 | seqhost__t1 | pregrt_ff_hold | 4.1 | last meaningful line 0.0 h ago (887/887 lines) | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-sle_ctl__cla4f6f12f-2525011 | sle_ctl | postplace_setup | 3.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1253201 | sle_hc0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1226919 | sle_hc2 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1214655 | sle_st_a_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-483941 | sle_st_a_v1 | 3_5_place_dp | 0.8 | last meaningful line -0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-551508 | sle_st_a_v2 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (189/189 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_su_l1__cl5ea486db-1542780 | sle_su_l1 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2100709 | slw_fe_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_fe_v2__cle312294d-17811 | slw_fe_v2 | postplace_setup | 2.5 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1225098 | slw_hc2 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3296602 | slw_hc2 | tt_setup_repair | 9.2 | repair_Violations best 46351 last 46351 rows 20 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1686364 | slw_hc3 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (7115/7115 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-392184 | slw_st_a_v1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-157460 | slw_su_c | hat_gate_before_TT | 12.8 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4-1040460 | svc_hi_dsdv_svc_rs__t4 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | eco2-fin-624971 | eco2-fin | 6_report | 0.7 | last meaningful line 0.3 h ago (44/44 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-156952-3656 | 156952 | detail | 6.0 | last meaningful line 0.3 h ago (372/372 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | otc-1834046-27678 | 1834046 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (235/236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1889479-2097 | 1889479 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-2049880-7252 | 2049880 | combo | 0.1 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3834696-24385 | 3834696 | - | 21.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3963031-23540 | 3963031 | 5_2_route | 7.4 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | svc-arrival-fable-bind23 | svc-arrival-fable-bind23 | plan_gate_pre | 0.3 | last meaningful line 0.1 h ago (8562/8562 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 8.5 | drt_violations best 182170 last 182170 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | dpkit-KIT-2976598 | KIT | 5_2_route | 8.4 | drt_violations best 55445 last 55445 rows 2 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-2559779 | coll_core | 5_2_route | 17.4 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-1703379 | dsdv_slice_c1x_C__t3 | 4_1_cts | 12.8 | last meaningful line 0.0 h ago (7760/7760 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-early_reset_route-2313001 | early_reset_route | tt_setup_repair_grt | 15.2 | repair_Violations best 827 last 905 rows 140 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_h-104640 | hd_lep0N_h | postplace_setup | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-906764 | kv3_hg_v1p2 | 5_1_grt | 7.2 | last meaningful line 1.5 h ago (318/1326 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1869666 | ot_s81sl_leaf__t74 | 5_1_grt | 9.4 | last meaningful line 0.1 h ago (171/171 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-869782 | ot_s81sl_leaf__t74 | 5_2_route | 7.2 | drt_violations best 103706 last 103706 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-reserve_route-1015301 | reserve_route | tt_setup_repair_grt | 15.8 | repair_Viol best 1322 last 1322 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-serdes__t13-4137738 | serdes__t13 | 5_1_grt | 7.7 | last meaningful line 0.1 h ago (2359/2391 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-3697067 | sle_ctl | pregrt_ff_hold | 11.4 | repair_TNS best 203953 last 203953 rows 1057 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv4242de79-3503681 | sle_st_a_v2 | tt_setup_repair | 0.9 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-1506383 | slw_su_c | 5_1_grt | 12.9 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.4 h < 6 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (12032/12032 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | eco2-base-4133996 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1923373-17932 | 1923373 | base | 2.4 | last meaningful line 2.0 h ago (90/90 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-3697905-28121 | 3697905 | generate_abstract | 0.7 | last meaningful line 0.5 h ago (82/82 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3709108-21585 | 3709108 | generate_abstract | 0.7 | last meaningful line 0.5 h ago (82/82 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-3773589-32387 | 3773589 | 5_2_route | 7.8 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | so_150196_ff_25764 | so_150196_ff_25764 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_150196_tt_25764 | so_150196_tt_25764 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_su_l1__cl5ea486db-1994713 | sle_su_l1 | 5_2_route | 8.7 | drt_violations best 25696 last 25696 rows 3 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | eco-guard-drt-16593 | eco-guard-drt | 5_2_route | 1.1 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-1333002-5736 | 1333002 | - | 6.4 |  | NO-DATA: no log found |  |
| intel2 | otc-148957-2301 | 148957 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | prd-eco4-i1t-4107454 | eco4-i1t | 5_2_route | 1.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_539952_pg_71344 | so_539952_pg_71344 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_94983_pg_61636 | so_94983_pg_61636 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 30.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc9 | dpkit-KIT-1986106 | KIT | 5_2_route | 12.6 |  | KEEP: COL-STUCK37/	COL-STUCK37	private resume of the 37 column CTS-stops (pregrt_ff_ho |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-455466 | ot_s81sl_leaf__t60 | 5_2_route | 12.3 | drt_violations best 2251 last 13534 rows 18 | before-window best 3755, window best 2251 | PROGRESS: drt_violations improved 40.1 % in window |  |
| epyc10 | otc-1033447-29218 | 1033447 | 5_2_route | 7.5 | drt_violations best 102998 last 102998 rows 1 | before-window best 102998, window best 102998 | PROGRESS: drt_violations: active iteration at 54067 < best completed total 102998 (in-iter |  |
| epyc10 | otc-1883357-17027 | 1883357 | flow | 10.8 | repair_Violations best 0 last 0 rows 1 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc10 | otc-2510097-20749 | 2510097 | run | 6.4 | last meaningful line 5.5 h ago (1269/1269 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 17.0 | drt_violations best 398647 last 398647 rows 1 | before-window best 398647, window best 398647 | PROGRESS: drt_violations: active iteration at 182460 < best completed total 398647 (in-ite |  |
| epyc10 | p3ovf-route-v1 | p3ovf-route-v1 | 5_2_route | 12.8 | drt_violations best 51788 last 51788 rows 3 | before-window best 314981, window best 51788 | PROGRESS: drt_violations improved 83.6 % in window |  |
| epyc13 | otc-1219786-18763 | 1219786 | route | 12.6 | last meaningful line 0.3 h ago (3730/3730 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-209515-10808 | 209515 | 5_2_route | 16.9 | drt_violations best 38489 last 38489 rows 8 | before-window best 595832, window best 38489 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-2816358 | ot_s81sl_leaf__t46 | 5_2_route | 21.2 | drt_violations best 296411 last 296411 rows 7 | before-window best 311302, window best 296411 | PROGRESS: drt_violations improved 4.8 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t46-3284766 | ot_s81sl_leaf__t46 | 5_2_route | 20.9 | drt_violations best 359364 last 359364 rows 3 | before-window best 626172, window best 359364 | PROGRESS: drt_violations improved 42.6 % in window |  |
| epyc7 | otc-1270712-2939 | 1270712 | fit_grt | 6.9 | repair_TNS best 13054.4 last 13054.4 rows 9 | before-window best 14341.3, window best 13054.4 | PROGRESS: repair_TNS improved 9.0 % in window |  |
| epyc7 | otc-1439660-11612 | 1439660 | 5_2_route | 6.9 | drt_violations best 0 last 0 rows 10 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | otc-2577997-30460 | 2577997 | route | 6.5 | last meaningful line 0.1 h ago (337/337 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-1581470 | cbn_q00 | tt_setup_repair | 1.8 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1437044 | cbx_q10 | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-2384347 | cbx_q10 | 5_1_grt | 4.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_2_route | 64.1 | drt_violations best 103391 last 103391 rows 3 | before-window best 538865, window best 103391 | PROGRESS: drt_violations improved 80.8 % in window |  |
| epyc8 | dpkit-kit-1725815 | kit | 4_1_cts | 6.8 | last meaningful line 0.0 h ago (7995/7996 lines) | PROGRESS: log still growing |  |
| epyc8 | drcabort-router-3155399 | drcabort-router | route | 17.0 | last meaningful line 0.2 h ago (2006/2006 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-1433455-10307 | 1433455 | eco | 0.3 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv-985998 | kv3_pv | 5_2_route | 19.0 | drt_violations best 363237 last 363237 rows 1 | before-window best 363237, window best 363237 | PROGRESS: drt_violations: active iteration at 353915 < best completed total 363237 (in-ite |  |
| epyc9 | otc-180610-11730 | 180610 | admitted | 7.6 | last meaningful line 0.1 h ago (378/378 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-337566-17305 | 337566 | resume | 7.5 | last meaningful line 0.4 h ago (431/431 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3449356-1256 | 3449356 | eco | 0.9 | repair_Violations best 0 last 0 rows 7 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | otc-3938004-15419 | 3938004 | route | 7.7 | last meaningful line 0.2 h ago (335/335 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2039369 | serdes__t1 | 5_2_route | 23.0 | drt_violations best 1771 last 1771 rows 9 | before-window best 142073, window best 1771 | PROGRESS: drt_violations improved 98.8 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-892107 | serdes__t1 | 5_2_route | 12.7 | drt_violations best 8 last 8 rows 17 | before-window best 117649, window best 8 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | otc-2093343-9648 | 2093343 | 4_1_cts | 11.6 | last meaningful line 0.3 h ago (12922/12922 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-1760977-6372 | 1760977 | 5_2_route | 12.9 | drt_violations best 1 last 1 rows 47 | before-window best 32, window best 1 | END-EARLY: flat low plateau at 1 violations: route ends after the running iteration, ECO ne |  |

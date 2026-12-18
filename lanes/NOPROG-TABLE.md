# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 63, 'NO-DATA': 36, 'KEEP': 15, 'PROGRESS': 15, 'PAUSED': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 36.4 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 31.9 | last meaningful line 19.8 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 65.6 | last meaningful line 29.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 29.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 43.2 | last meaningful line 24.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 17.0 | drt_violations best 1499 last 4199 rows 27 | before-window best 1499, window best 1917 | NO-PROGRESS: drt_violations best 1917 vs 1499 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 35.9 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 55.8 | grt rounds 2 overflow 5:72738 -> 10:54348 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.4 | grt rounds 3 overflow 5:42253 -> 10:1360 -> 15:702 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-3640995 | cbn_q00 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (350/1368 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-3469065 | cbx_q10 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (349/350 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-59278 | ot_s81sl_leaf__t29 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (232/232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3833843 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.8 | last meaningful line 0.5 h ago (286/286 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1516/1516 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-1028475 | svc_lo_dsdv_svc_rs__t7 | 1_synth | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-111034-6723 | 111034 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3186998-25843 | 3186998 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | beautiful_nobel | beautiful_nobel | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | competent_poitras | competent_poitras | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | cool_sanderson | cool_sanderson | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 2.9 | overflow best 0.6378 last 0.7874 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 2.6 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | elegant_einstein | elegant_einstein | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | jolly_brattain | jolly_brattain | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | laughing_hamilton | laughing_hamilton | truth | 0.5 |  | NO-DATA: empty log |  |
| epyc13 | musing_edison | musing_edison | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | nifty_benz | nifty_benz | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-1108024-6770 | 1108024 | drc_after | 1.5 | last meaningful line 1.3 h ago (203/203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1109208-18130 | 1109208 | drc_after | 1.5 | last meaningful line 1.3 h ago (203/203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-1689827-26634 | 1689827 | drc_after | 1.2 | last meaningful line 1.0 h ago (202/202 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-1701013-10896 | 1701013 | drc_after | 1.2 | last meaningful line 1.0 h ago (202/202 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2875105-19031 | 2875105 | drc_before | 0.5 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3367833-13870 | 3367833 | drc_after | 0.2 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3458657-21098 | 3458657 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3747837-18880 | 3747837 | macros_only_6 | 2.5 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | t87resume-4070395 | t87resume | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | distracted_swanson | distracted_swanson | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (289/294 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.3 | last meaningful line 0.8 h ago (290/294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 3_3_place_gp | 2.7 | overflow best 0.4331 last 0.4331 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-797296 | kv3_pv_v4ne | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-708600 | slw_stm_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (8498/8499 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 3.6 | last meaningful line 2.0 h ago (98/98 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 3.5 | repair_Violations best 456106 last 456106 rows 24 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 4.2 |  | NO-DATA: no log found |  |
| epyc14 | epic_villani | epic_villani | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2711560-26659 | 2711560 | drc_t96 | 1.3 | last meaningful line 1.0 h ago (324/324 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-3410386-30987 | 3410386 | drc_before | 0.9 | last meaningful line 0.8 h ago (383/383 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-518852-11956 | 518852 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-519657-18172 | 519657 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | stupefied_payne | stupefied_payne | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | adoring_meninsky | adoring_meninsky | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (331/331 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 6.8 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 4_1_cts | 1.5 | last meaningful line 0.2 h ago (12149/12149 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 3.9 | last meaningful line 0.5 h ago (441/442 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 5_1_grt | 3.6 | last meaningful line 1.5 h ago (410/1427 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 3.8 | last meaningful line 0.3 h ago (418/419 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 5.6 |  | NO-DATA: no log found |  |
| epyc7 | focused_liskov | focused_liskov | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 2.6 |  | NO-DATA: no log found |  |
| epyc7 | youthful_morse | youthful_morse | - | 3.9 |  | NO-DATA: no log found |  |
| epyc7 | zealous_perlman | zealous_perlman | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.8 | drt_violations best 201700 last 201700 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1014493 | slw_sc_v1 | 5_2_route | 1.2 | last meaningful line 0.1 h ago (346/347 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2696145 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (98/98 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.2 | overflow best 0.6485 last 0.6485 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-3945695 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (6/6 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 5.7 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (5268/5268 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (5399/5400 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.7 | last meaningful line 2.5 h ago (50/50 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.6 | last meaningful line 0.1 h ago (6392/6392 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 5.7 | last meaningful line 0.5 h ago (8370/8370 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.4 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (10513/10513 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 2.1 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_1_grt | 2.1 | last meaningful line 0.1 h ago (365/369 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | elegant_shamir | elegant_shamir | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | thirsty_yonath | thirsty_yonath | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | trusting_jepsen | trusting_jepsen | - | 3.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-1527763 | dsdv_slice_c1x_C__t9 | 5_1_grt | 1.6 | last meaningful line 0.8 h ago (1410/2419 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t72-3706528 | ot_s81sl_leaf__t72 | 3_3_place_gp | 0.7 | overflow best 0.4323 last 0.4323 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3705879 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.7 | overflow best 0.3087 last 0.3087 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-1872958 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | unruffled_gould | unruffled_gould | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3809594-16472 | 3809594 | merged_34 | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3875891-31330 | 3875891 | merged_23 | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3893051-15352 | 3893051 | merged_22 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 40.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 61.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2720379-30215 | 2720379 | merged.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1776911 | col_h9_r0_p1__t1 | 5_1_grt | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 5_1_grt | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_2_route | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 23.3 | last meaningful line 7.3 h ago (1394/2407 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 16.4 | last meaningful line 0.4 h ago (1437/1437 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 6.7 | last meaningful line 6.3 h ago (331/1348 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 7.3 | last meaningful line 7.3 h ago (13/13 lines) | PROGRESS: computing (0.98 cores), quiet 7.25 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 6.6 | last meaningful line 6.3 h ago (10/10 lines) | PROGRESS: computing (0.99 cores), quiet 6.29 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | abstract_exact | 19.5 | last meaningful line 0.2 h ago (7/7 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 39.1 |  | PAUSED: Docker reports the container paused |  |

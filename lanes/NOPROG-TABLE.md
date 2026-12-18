# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 13:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 60, 'NO-DATA': 40, 'KEEP': 14, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 36.9 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 32.4 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 17.5 | drt_violations best 1499 last 4199 rows 27 | before-window best 1499, window best 1917 | NO-PROGRESS: drt_violations best 1917 vs 1499 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.4 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 56.3 | grt rounds 2 overflow 5:72738 -> 10:54348 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.9 | grt rounds 3 overflow 5:42253 -> 10:1360 -> 15:702 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-1527763 | dsdv_slice_c1x_C__t9 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:20796 -> 10:1156 | GRT-LABEL: DESIGN-FAIL: overflow 1156 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-3640995 | cbn_q00 | 5_2_route | 1.3 | last meaningful line 0.1 h ago (364/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-3469065 | cbx_q10 | 5_2_route | 1.4 | drt_violations best 27313 last 27313 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3e-100528 | kv3_pv_v3e | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3833843 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.3 | last meaningful line 1.0 h ago (287/287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.9 | overflow best 0.8995 last 0.8995 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 0.9 | overflow best 0.8001 last 0.8001 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-1028475 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.8 | repair_Viol best 4112 last 4112 rows 1369 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-111034-6723 | 111034 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3186998-25843 | 3186998 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (13/13 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3498476-20227 | 3498476 | run | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | beautiful_nobel | beautiful_nobel | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | bold_chatterjee | bold_chatterjee | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | brave_heyrovsky | brave_heyrovsky | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 3_5_place_dp | 3.4 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 3.1 | last meaningful line 0.3 h ago (386/386 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | elastic_elion | elastic_elion | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | jolly_brattain | jolly_brattain | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1689827-26634 | 1689827 | drc_after | 1.7 | last meaningful line 1.5 h ago (202/202 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1701013-10896 | 1701013 | drc_after | 1.7 | last meaningful line 1.5 h ago (202/202 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-183907-190 | 183907 | drc_after | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2875105-19031 | 2875105 | drc_before | 1.0 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3367833-13870 | 3367833 | drc_after | 0.7 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3458657-21098 | 3458657 | run | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3747837-18880 | 3747837 | merged_14 | 3.0 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3774479-22955 | 3774479 | drc_after | 0.5 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-380163-29644 | 380163 | drc_after | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | priceless_lederberg | priceless_lederberg | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | sharp_montalcini | sharp_montalcini | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | t87resume-4070395 | t87resume | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | wizardly_lederberg | wizardly_lederberg | truth | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | distracted_swanson | distracted_swanson | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.1 | last meaningful line 1.5 h ago (289/295 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 3.8 | last meaningful line 1.3 h ago (290/296 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 3_3_place_gp | 3.2 | overflow best 0.3318 last 0.5167 rows 105 | YOUNG: stage 0.9 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-797296 | kv3_pv_v4ne | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (7627/7627 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | 5_2_route | 0.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-708600 | slw_stm_v1 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (326/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 4.1 | last meaningful line 2.5 h ago (98/98 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.0 | repair_Violations best 369726 last 369726 rows 32 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | exciting_wilbur | exciting_wilbur | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-970240-22065 | 970240 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-980856-25574 | 980856 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-996953-31142 | 996953 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_1114069_ff_92597 | so_1114069_ff_92597 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1114069_tt_92597 | so_1114069_tt_92597 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1143540_ff_28151 | so_1143540_ff_28151 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_1143540_tt_28151 | so_1143540_tt_28151 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 5.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 5_1_grt | 7.0 | last meaningful line 0.2 h ago (429/1440 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 4_1_cts | 2.0 | last meaningful line 0.6 h ago (12149/12149 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 4.4 | drt_violations best 106289 last 106289 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 5_1_grt | 4.1 | last meaningful line 2.0 h ago (410/1429 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 4.3 | last meaningful line 0.3 h ago (422/423 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 6.1 |  | NO-DATA: no log found |  |
| epyc7 | focused_liskov | focused_liskov | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | hungry_banzai | hungry_banzai | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | nifty_euler | nifty_euler | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | zealous_perlman | zealous_perlman | - | 2.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.3 | drt_violations best 201700 last 201700 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1014493 | slw_sc_v1 | 5_2_route | 1.7 | drt_violations best 70627 last 70627 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2696145 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 2.7 | last meaningful line 1.3 h ago (98/98 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 2.7 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_111739_ff_76578 | so_111739_ff_76578 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | so_111739_tt_76578 | so_111739_tt_76578 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | cool_villani | cool_villani | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (5594/5595 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 4_1_cts | 6.3 | last meaningful line 0.0 h ago (5577/5577 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.2 | last meaningful line 3.0 h ago (50/50 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 4_1_cts | 6.1 | last meaningful line 0.1 h ago (6483/6483 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 6.2 | last meaningful line 1.0 h ago (8370/8370 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.9 | last meaningful line 0.3 h ago (10614/10614 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.4 | last meaningful line 0.1 h ago (119/119 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 2.6 | last meaningful line 0.1 h ago (392/393 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (365/1382 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | pensive_keldysh | pensive_keldysh | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | thirsty_yonath | thirsty_yonath | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-ot_s81sl_leaf__t72-3706528 | ot_s81sl_leaf__t72 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3705879 | ot_s81sl_leaf__t8 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-1872958 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.0 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (96/96 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | nice_noether | nice_noether | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3809594-16472 | 3809594 | shorts | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3875891-31330 | 3875891 | deck_pin | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3893051-15352 | 3893051 | merged_36 | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 40.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 61.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2720379-30215 | 2720379 | macros_only.clip | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 5_1_grt | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_2_route | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 7.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 23.8 | last meaningful line 7.8 h ago (1394/2409 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 16.9 | last meaningful line 0.0 h ago (1483/1483 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 7.2 | last meaningful line 6.8 h ago (331/1350 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 7.8 | last meaningful line 7.8 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 7.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 7.1 | last meaningful line 6.8 h ago (10/10 lines) | PROGRESS: computing (0.99 cores), quiet 6.79 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | abstract_exact | 20.0 | last meaningful line 0.3 h ago (10/10 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

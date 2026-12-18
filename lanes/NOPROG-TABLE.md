# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 12:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 65, 'NO-DATA': 38, 'KEEP': 15, 'PROGRESS': 14, 'PAUSED': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 35.7 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 31.2 | last meaningful line 19.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 19.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 64.8 | last meaningful line 29.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 29.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 42.5 | last meaningful line 24.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 35.1 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 55.1 | grt rounds 2 overflow 5:72738 -> 10:54348 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:42253 -> 10:1360 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-1527763 | dsdv_slice_c1x_C__t9 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:20796 -> 10:1156 | GRT-LABEL: DESIGN-FAIL: overflow 1156 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-3640995 | cbn_q00 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5713/5713 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-3469065 | cbx_q10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5017/5017 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3833843 | ot_s81sl_leaf__t7 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_su_c-1299058 | sle_su_c | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2062620-13030 | 2062620 | run | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_652932_ff_20879 | so_652932_ff_20879 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_652932_tt_20879 | so_652932_tt_20879 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | beautiful_nobel | beautiful_nobel | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | cool_sanderson | cool_sanderson | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | cranky_chandrasekhar | cranky_chandrasekhar | truth | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | selrange | 1.9 |  | NO-DATA: empty log |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | elated_yonath | elated_yonath | truth | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | jolly_brattain | jolly_brattain | - | 1.9 |  | NO-DATA: no log found |  |
| epyc13 | musing_edison | musing_edison | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | nostalgic_zhukovsky | nostalgic_zhukovsky | truth | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | objective_blackburn | objective_blackburn | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1108024-6770 | 1108024 | drc_after | 0.8 | last meaningful line 0.5 h ago (203/203 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-1109208-18130 | 1109208 | drc_after | 0.8 | last meaningful line 0.5 h ago (203/203 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-135968-9494 | 135968 | drc_after | 1.4 | last meaningful line 1.0 h ago (207/207 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1689827-26634 | 1689827 | drc_after | 0.5 | last meaningful line 0.3 h ago (202/202 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-1701013-10896 | 1701013 | drc_after | 0.5 | last meaningful line 0.3 h ago (202/202 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3642099-3227 | 3642099 | run | 1.8 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3642141-9259 | 3642141 | run | 1.8 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-3747837-18880 | 3747837 | macros_only_10 | 1.8 | last meaningful line 0.0 h ago (773/773 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-397263-21516 | 397263 | drc_after | 1.2 | last meaningful line 1.0 h ago (207/207 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | t87resume-4070395 | t87resume | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | distracted_swanson | distracted_swanson | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (289/291 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (290/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 3_1_place_gp_skip_io | 1.9 | overflow best 0.6193 last 0.6803 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-3681840 | kv3_pv_v4ne | 3_4_place_resized | 2.0 | last meaningful line 0.2 h ago (397/397 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-3537919 | kv3_pv_v6 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-2158957 | slw_stm_v1 | 3_3_place_gp | 0.8 | overflow best 0.4967 last 0.4967 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 2.9 | last meaningful line 1.3 h ago (98/98 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 2.8 | repair_Violations best 636388 last 636388 rows 15 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 3.4 |  | NO-DATA: no log found |  |
| epyc14 | exciting_merkle | exciting_merkle | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | intelligent_germain | intelligent_germain | - | 3.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1506549-26038 | 1506549 | drc_before | 1.1 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1640243-20696 | 1640243 | drc_t96 | 1.0 | last meaningful line 0.8 h ago (299/299 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1909930-11326 | 1909930 | drc_before | 0.9 | last meaningful line 0.5 h ago (361/361 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2020838-11239 | 2020838 | drc_t96 | 0.8 | last meaningful line 0.8 h ago (322/322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2379762-31493 | 2379762 | drc_before | 0.7 | last meaningful line 0.5 h ago (361/361 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2711560-26659 | 2711560 | drc_t96 | 0.5 | last meaningful line 0.3 h ago (324/324 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3410386-30987 | 3410386 | drc_before | 0.1 | last meaningful line 0.1 h ago (383/383 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-489587-21693 | 489587 | drc_t96 | 1.6 | last meaningful line 1.5 h ago (263/263 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-992430-5422 | 992430 | drc_t96 | 1.4 | last meaningful line 1.3 h ago (289/289 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | t87fix-1483904 | t87fix | - | 4.4 |  | NO-DATA: no log found |  |
| epyc7 | adoring_meninsky | adoring_meninsky | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 4_1_cts | 5.8 | last meaningful line 4.3 h ago (19953/19953 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 4_1_cts | 6.0 | last meaningful line 4.1 h ago (19887/19887 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 3.2 | last meaningful line 0.2 h ago (437/438 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 5_1_grt | 2.8 | last meaningful line 0.8 h ago (410/1423 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 3.0 | last meaningful line 0.2 h ago (412/413 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 4.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | suspicious_perlman | suspicious_perlman | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | youthful_morse | youthful_morse | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | zealous_perlman | zealous_perlman | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 4.0 | drt_violations best 201700 last 201700 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1014493 | slw_sc_v1 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (525/531 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2696145 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 1.4 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.9156 last 0.9241 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-3945695 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (6/6 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | adoring_jones | adoring_jones | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 5.0 | last meaningful line 1.3 h ago (51/51 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 4_1_cts | 5.0 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.9 | last meaningful line 1.8 h ago (50/50 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 4.7 | last meaningful line 0.1 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (8360/8360 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.2 h ago (76/76 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 4.7 | last meaningful line 2.3 h ago (57/57 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.2 | overflow best 0.3324 last 0.3668 rows 68 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (380/1397 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-2984343 | kv3_pv_v4e | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 5.9 | last meaningful line 5.5 h ago (331/1348 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | laughing_goodall | laughing_goodall | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 5.9 | last meaningful line 5.5 h ago (10/10 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | stupefied_bartik | stupefied_bartik | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | thirsty_yonath | thirsty_yonath | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | trusting_jepsen | trusting_jepsen | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-1872958 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 0.7 | repair_Remaining best 699198 last 699198 rows 132 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2123380_short_c6d3baaca1 | so_2123380_short_c6d3baaca1 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3809594-16472 | 3809594 | macros_only_35 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3875891-31330 | 3875891 | macros_only_32 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3893051-15352 | 3893051 | macros_only_36 | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 39.4 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 60.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 60.2 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1776911 | col_h9_r0_p1__t1 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 16.3 | drt_violations best 1499 last 8753 rows 26 | before-window best 1499, window best 1917 | PROGRESS: drt_violations: falling inside the active iteration (8753 -> 5558) |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 22.5 | last meaningful line 6.5 h ago (1394/2407 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 15.6 | last meaningful line 0.2 h ago (1435/1435 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 6.5 | last meaningful line 6.5 h ago (13/13 lines) | PROGRESS: computing (0.98 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | generate_abstract | 18.7 | last meaningful line 0.3 h ago (63/63 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 38.3 |  | PAUSED: Docker reports the container paused |  |

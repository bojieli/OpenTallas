# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 66, 'NO-DATA': 34, 'KEEP': 13, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 37.4 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 32.9 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.9 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 56.8 | grt rounds 2 overflow 5:72738 -> 10:54348 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 7.4 | grt rounds 3 overflow 5:42253 -> 10:1360 -> 15:702 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-3640995 | cbn_q00 | 5_2_route | 1.8 | drt_violations best 39362 last 39362 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-cbx_q10__cl94a12200_h-3469065 | cbx_q10 | 6_report | 1.9 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3e-100528 | kv3_pv_v3e | 3_1_place_gp_skip_io | 0.8 | overflow best 0.0992 last 0.0992 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2515166 | ot_s81sl_leaf__t29 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3833843 | ot_s81sl_leaf__t7 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-1028475 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-111034-6723 | 111034 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-2049218-6679 | 2049218 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3170125 | s2eco-dp_kv3_pv_v6n | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | beautiful_nobel | beautiful_nobel | - | 3.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 3_5_place_dp | 3.9 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 3.6 | last meaningful line 0.1 h ago (391/392 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | jovial_mayer | jovial_mayer | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-183907-190 | 183907 | drc_before | 0.6 | last meaningful line 0.3 h ago (209/209 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2875105-19031 | 2875105 | drc_before | 1.5 | last meaningful line 0.3 h ago (235/235 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3367833-13870 | 3367833 | drc_after | 1.2 | last meaningful line 0.3 h ago (215/215 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3458657-21098 | 3458657 | run | 1.2 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-3747837-18880 | 3747837 | parent_only_13 | 3.5 | last meaningful line -0.0 h ago (2805/2805 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3774479-22955 | 3774479 | drc_before | 1.0 | last meaningful line 0.3 h ago (209/209 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-380163-29644 | 380163 | drc_before | 0.6 | last meaningful line 0.3 h ago (209/209 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-725714-3369 | 725714 | drc_before | 0.4 | last meaningful line 0.2 h ago (209/209 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-866230-4905 | 866230 | drc_before | 0.3 | last meaningful line 0.2 h ago (235/235 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-925388-27736 | 925388 | drc_after | 0.3 | last meaningful line 0.2 h ago (215/215 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1154093_short_1aaa5b470a | so_1154093_short_1aaa5b470a | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1466767_pg_29a889d261 | so_1466767_pg_29a889d261 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | t87resume-4070395 | t87resume | - | 3.3 |  | NO-DATA: no log found |  |
| epyc13 | trusting_liskov | trusting_liskov | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.6 | last meaningful line 2.0 h ago (289/296 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 4.3 | last meaningful line 1.8 h ago (290/297 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 3_3_place_gp | 3.7 | overflow best 0.3318 last 0.6295 rows 177 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-797296 | kv3_pv_v4ne | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7330/7330 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (356/1363 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | 5_2_route | 1.3 | last meaningful line 0.1 h ago (363/364 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-708600 | slw_stm_v1 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (340/341 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 4.6 | last meaningful line 3.0 h ago (98/98 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.5 | repair_Violations best 319131 last 319131 rows 39 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 5.2 |  | NO-DATA: no log found |  |
| epyc14 | laughing_cori | laughing_cori | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1438816-17289 | 1438816 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-1439296-14965 | 1439296 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-980856-25574 | 980856 | run | 0.8 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_1143540_ff_28151 | so_1143540_ff_28151 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_1143540_tt_28151 | so_1143540_tt_28151 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | affectionate_leakey | affectionate_leakey | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 7.8 | last meaningful line 0.5 h ago (394/1413 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 4.9 | drt_violations best 106289 last 106289 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 4.8 | drt_violations best 115056 last 115056 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 6.6 |  | NO-DATA: no log found |  |
| epyc7 | focused_liskov | focused_liskov | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | hardcore_margulis | hardcore_margulis | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | magical_hugle | magical_hugle | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 5.8 | drt_violations best 32557 last 32557 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1014493 | slw_sc_v1 | 5_2_route | 2.2 | drt_violations best 8146 last 8146 rows 3 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2696145 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 3.2 | last meaningful line 1.8 h ago (98/98 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 3.2 | last meaningful line 0.3 h ago (98/98 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_111739_ff_76578 | so_111739_ff_76578 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_111739_tt_76578 | so_111739_tt_76578 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | angry_chatelet | angry_chatelet | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 6.7 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 4_1_cts | 6.8 | last meaningful line 0.0 h ago (5690/5690 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 4_1_cts | 6.8 | last meaningful line 0.2 h ago (5617/5617 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.7 | last meaningful line 3.5 h ago (50/50 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (6563/6563 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 6.4 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 6.7 | last meaningful line 1.5 h ago (8370/8370 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 5_1_grt | 6.4 | last meaningful line 0.3 h ago (401/1405 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 6.4 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 6.4 | last meaningful line 0.0 h ago (10790/10790 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 3.1 | last meaningful line 0.3 h ago (396/397 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (1481/1487 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (360/1371 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | festive_hellman | festive_hellman | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | heuristic_almeida | heuristic_almeida | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | thirsty_yonath | thirsty_yonath | - | 1.9 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-1527763 | dsdv_slice_c1x_C__t9 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (1255/1255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t72-3706528 | ot_s81sl_leaf__t72 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3705879 | ot_s81sl_leaf__t8 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-1872958 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.5 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 2.3 | last meaningful line 0.8 h ago (96/96 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | happy_khorana | happy_khorana | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | so_3904888_ff_64604 | so_3904888_ff_64604 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel2 | so_3904888_tt_64604 | so_3904888_tt_64604 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1471754-25233 | 1471754 | witness_parent | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3875891-31330 | 3875891 | shorts | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3893051-15352 | 3893051 | shorts | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 41.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 62.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2720379-30215 | 2720379 | macros_only_22 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_2_route | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 18.0 | drt_violations best 1499 last 4199 rows 27 | before-window best 1499, window best 1917 | PROGRESS: drt_violations: falling inside the active iteration (4199 -> 3800) |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 24.3 | last meaningful line 8.3 h ago (1394/2409 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 17.4 | last meaningful line 0.2 h ago (1545/1545 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 7.7 | last meaningful line 7.3 h ago (331/1350 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 8.3 | last meaningful line 8.3 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 8.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 7.6 | last meaningful line 7.3 h ago (10/10 lines) | PROGRESS: computing (0.98 cores), quiet 7.29 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

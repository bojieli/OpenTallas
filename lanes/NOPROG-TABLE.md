# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 18:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 69, 'NO-DATA': 20, 'KEEP': 15, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 41.7 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 37.2 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 22.3 | drt_violations best 1499 last 3106 rows 32 | before-window best 1499, window best 3106 | NO-PROGRESS: drt_violations best 3106 vs 1499 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 41.1 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 8.5 | grt rounds 2 overflow 5:90017 -> 10:34258 | GRT-LABEL: DESIGN-FAIL: overflow 34258 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 61.1 | grt rounds 3 overflow 5:72738 -> 10:54348 -> 15:46501 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:8531 -> 10:5155 | GRT-LABEL: DESIGN-FAIL: overflow 5155 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v3e-3201707 | kv3_pv_v3e | 5_2_route | 2.8 | last meaningful line 0.2 h ago (433/434 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 4.3 | overflow best 0.9554 last 0.9554 rows 14 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1021443 | ot_s81sl_leaf__t29 | 5_2_route | 2.0 | drt_violations best 46688 last 46688 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.7 | last meaningful line 2.3 h ago (99/99 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.7 | last meaningful line 4.0 h ago (90/90 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-768419 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.6 | last meaningful line 2.0 h ago (95/95 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.7 | last meaningful line 4.0 h ago (83/83 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1040432 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.5 | last meaningful line 1.3 h ago (106/106 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dplneg-armA_t4att | dplneg-armA_t4att | neg | 1.5 | repair_Violations best 16128 last 16128 rows 124 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dplneg-armA_w | dplneg-armA_w | neg | 0.1 | repair_Violations best 230941 last 230941 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dplneg-gw_t1 | dplneg-gw_t1 | neg | 0.1 | repair_Violations best 2.50962e+06 last 2.50962e+06 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dplneg-gw_t6 | dplneg-gw_t6 | neg | 0.1 | repair_Violations best 4.39814e+06 last 4.39814e+06 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-3538259-7761 | 3538259 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | so_955480_ff_50160 | so_955480_ff_50160 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_955480_tt_50160 | so_955480_tt_50160 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 5_1_grt | 8.1 | last meaningful line 0.3 h ago (358/1364 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 7.9 | drt_violations best 65937 last 65937 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 6.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3720960-23820 | 3720960 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_1_grt | 3.9 | last meaningful line 2.3 h ago (1661/1667 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 1.7 | last meaningful line 1.0 h ago (110/110 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-3778866 | kv3_pv_v2ne | 3_3_place_gp | 1.0 | overflow best 0.6411 last 0.6411 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 5_2_route | 5.4 | drt_violations best 97916 last 97916 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3172518 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.8 | overflow best 0.6471 last 0.6471 rows 19 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (8898/8898 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1866392 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.7 | last meaningful line 1.5 h ago (100/100 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 9.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-158740-3574 | 158740 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-187270-31241 | 187270 | route | 0.2 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-187678-4605 | 187678 | route | 0.2 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-201440-31792 | 201440 | route | 0.2 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-278032-23533 | 278032 | route | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-317412-10979 | 317412 | route | 0.1 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3626450-3036 | 3626450 | full | 1.2 | last meaningful line 0.5 h ago (675/675 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-4079800-17319 | 4079800 | route | 0.7 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-4155751-8060 | 4155751 | base.drc | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-4185814-4624 | 4185814 | run | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_22481_ff_61509 | so_22481_ff_61509 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_22481_tt_61509 | so_22481_tt_61509 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_2976419_pg_99867 | so_2976419_pg_99867 | pg_check | 0.8 | last meaningful line 0.3 h ago (52/52 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | so_2976556_pg_1896 | so_2976556_pg_1896 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_303313_ff_17102 | so_303313_ff_17102 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_303313_tt_17102 | so_303313_tt_17102 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_4074862_ff_63916 | so_4074862_ff_63916 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_4074862_tt_63916 | so_4074862_tt_63916 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1766962 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 2_1_floorplan | 2.5 | last meaningful line 2.0 h ago (1431/1431 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_2_route | 12.0 | last meaningful line 0.2 h ago (402/402 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_2_route | 6.7 | last meaningful line 0.2 h ago (407/408 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-2592723 | kv3_pv_v2e | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | abstract_exact | 9.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 10.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-191227-4853 | 191227 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (12/12 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-2837114-15327 | 2837114 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-489001 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 2.3 | last meaningful line 1.5 h ago (368/1377 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.5 | last meaningful line 4.5 h ago (98/98 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl5e017c6f-2346201 | s2eco-dp_slw_sc_v1 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | clever_jones | clever_jones | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 11.0 | last meaningful line 0.0 h ago (6850/6850 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 5_1_grt | 11.0 | last meaningful line 2.0 h ago (366/1381 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 5_1_grt | 11.0 | last meaningful line 2.0 h ago (367/1382 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 4_1_cts | 10.9 | last meaningful line 2.0 h ago (7025/7025 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 5_1_grt | 10.9 | last meaningful line 2.8 h ago (419/1429 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 5_1_grt | 10.9 | last meaningful line 0.8 h ago (402/1406 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 10.7 | last meaningful line 0.0 h ago (6006/6006 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 10.6 | last meaningful line 0.3 h ago (402/404 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 10.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 7.3 | drt_violations best 12628 last 12628 rows 2 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 7.3 | drt_violations best 139404 last 139404 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_2_route | 6.8 | drt_violations best 114376 last 114376 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-328904 | s2eco-dp_ot_s81sl_leaf__t56 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-3073008 | s2eco-dp_ot_s81sl_leaf__t6 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2489176 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-2527772 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_1_grt | 2.2 | last meaningful line 1.0 h ago (401/1408 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3251477 | dsdv_slice_iq_C__t1 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (391/393 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4ne-3709929 | kv3_pv_v4ne | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (357/361 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-1654686 | ot_s81sl_leaf__t8 | 5_1_grt | 2.1 | last meaningful line 1.3 h ago (372/1391 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.3 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | fervent_golick | fervent_golick | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 5.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-876866 | col_h9_r0_p2__t1 | 5_2_route | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2851979-20127 | 2851979 | merged_1 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2854982-25439 | 2854982 | merged_0 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2862150-2781 | 2862150 | merged_2 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2864100-7670 | 2864100 | deck_pin | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 45.4 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 66.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3539618 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2151652 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 8.9 | last meaningful line 7.3 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.8 | repair_Violations best 146367 last 146367 rows 110 | before-window best 636388, window best 146367 | PROGRESS: repair_Violations improved 77.0 % in window |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 9.0 | drt_violations best 7 last 7 rows 33 | before-window best 115056, window best 7 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 28.5 | last meaningful line 12.5 h ago (1394/2413 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 10.0 | drt_violations best 44 last 46 rows 54 | before-window best 201700, window best 44 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 21.6 | last meaningful line 0.4 h ago (1667/1667 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 11.7 | last meaningful line 10.0 h ago (324/351 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 10.7 | last meaningful line 0.1 h ago (8086/8086 lines) | PROGRESS: log still growing |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 11.9 | last meaningful line 11.5 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 11.54 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

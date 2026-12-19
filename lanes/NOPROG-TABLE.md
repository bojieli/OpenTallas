# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 17:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 68, 'NO-DATA': 19, 'KEEP': 17, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 40.9 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 36.4 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 21.5 | drt_violations best 1499 last 3115 rows 31 | before-window best 1499, window best 3115 | NO-PROGRESS: drt_violations best 3115 vs 1499 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 40.4 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.8 | grt rounds 2 overflow 5:90017 -> 10:34258 | GRT-LABEL: DESIGN-FAIL: overflow 34258 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 60.3 | grt rounds 3 overflow 5:72738 -> 10:54348 -> 15:46501 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pv_v3e-3201707 | kv3_pv_v3e | 5_2_route | 2.0 | last meaningful line 0.1 h ago (423/424 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 3.5 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1021443 | ot_s81sl_leaf__t29 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (379/380 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.0 | last meaningful line 1.5 h ago (99/99 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.9 | last meaningful line 3.3 h ago (90/90 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-768419 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.8 | last meaningful line 1.8 h ago (94/94 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.9 | last meaningful line 1.3 h ago (95/95 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.9 | last meaningful line 3.3 h ago (83/83 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1040432 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.7 | last meaningful line 0.5 h ago (106/106 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dplneg-armA_t4att | dplneg-armA_t4att | neg | 0.8 | repair_Violations best 48597 last 48597 rows 57 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dplneg-plain_t1 | dplneg-plain_t1 | neg | 0.8 | repair_Violations best 2.98468e+06 last 2.98468e+06 rows 19 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dplneg-plain_t6 | dplneg-plain_t6 | neg | 0.8 | repair_Violations best 2.40906e+06 last 2.40906e+06 rows 19 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | otc-3538259-7761 | 3538259 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-553128-8771 | 553128 | route | 0.0 | last meaningful line 0.0 h ago (1537/1537 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (6856/6856 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 7.1 | drt_violations best 232121 last 232121 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 5.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_1_grt | 3.2 | last meaningful line 1.5 h ago (1661/1667 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (110/110 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-3778866 | kv3_pv_v2ne | 2_3_floorplan_tapcell | 0.3 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 5_2_route | 4.7 | drt_violations best 97916 last 97916 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3172518 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.8 h ago (286/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | abstract_exact | 4.8 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-3641424 | slw_stm_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1866392 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 3.0 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 8.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-3626450-3036 | 3626450 | full | 0.5 | last meaningful line 0.2 h ago (651/651 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3647187-6266 | 3647187 | base.drc | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3744198-678 | 3744198 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3772837-21445 | 3772837 | base.drc | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3845626-23984 | 3845626 | abstract_exact | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3908822-14871 | 3908822 | base.drc | 0.1 | last meaningful line 0.1 h ago (15/15 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3915371-12061 | 3915371 | base.drc | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3955663-662 | 3955663 | base.drc | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-4005185-22380 | 4005185 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_coll_core-2410692 | s2eco-dp_coll_core | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2073242 | s2eco-dp_slw_su_c | - | 2.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2973537_pg_57191 | so_2973537_pg_57191 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_2976419_pg_99867 | so_2976419_pg_99867 | pg_check | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2976556_ff_1896 | so_2976556_ff_1896 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2976556_tt_1896 | so_2976556_tt_1896 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-3550421 | dsdv_slice_c1x_C__t3 | 3_5_place_dp | 2.0 | last meaningful line 0.2 h ago (35/35 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 2_1_floorplan | 1.7 | last meaningful line 1.3 h ago (1431/1431 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_2_route | 6.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-2798932 | kv3_pv_v2e | 3_3_place_gp | 0.8 | overflow best 0.1989 last 0.1989 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | abstract_exact | 8.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 10.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-191227-4853 | 191227 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-331876-27726 | 331876 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4181356-2215 | 4181356 | abstract_exact | 0.3 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-489001 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 1.5 | last meaningful line 0.7 h ago (368/1375 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.7 | last meaningful line 3.8 h ago (98/98 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-2295482-5410 | 2295482 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2302685-11387 | 2302685 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl5e017c6f-2346201 | s2eco-dp_slw_sc_v1 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 10.2 | last meaningful line 0.1 h ago (6786/6786 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 5_1_grt | 10.3 | last meaningful line 1.3 h ago (366/1377 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 5_1_grt | 10.3 | last meaningful line 1.3 h ago (367/1378 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 4_1_cts | 10.2 | last meaningful line 1.3 h ago (7025/7025 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 5_1_grt | 10.1 | last meaningful line 2.0 h ago (419/1427 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 9.9 | last meaningful line 0.0 h ago (7793/7793 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 5_1_grt | 10.2 | last meaningful line 0.1 h ago (402/403 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 9.9 | last meaningful line 2.5 h ago (5971/5971 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 9.9 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 9.4 | last meaningful line 0.1 h ago (11070/11070 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 6.6 | drt_violations best 103702 last 103702 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 6.6 | drt_violations best 139404 last 139404 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_2_route | 6.0 | drt_violations best 114376 last 114376 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | goofy_bell | goofy_bell | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-328904 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t6-3073008 | s2eco-dp_ot_s81sl_leaf__t6 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_1_grt | 1.5 | last meaningful line 0.3 h ago (401/1405 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3251477 | dsdv_slice_iq_C__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4ne-3709929 | kv3_pv_v4ne | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (91/91 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (7627/7627 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-1654686 | ot_s81sl_leaf__t8 | 5_1_grt | 1.3 | last meaningful line 0.5 h ago (372/1383 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 2.6 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | fervent_golick | fervent_golick | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 4.9 |  | NO-DATA: no log found |  |
| intel2 | zealous_antonelli | zealous_antonelli | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-876866 | col_h9_r0_p2__t1 | 5_1_grt | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2851979-20127 | 2851979 | merged.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2854982-25439 | 2854982 | merged.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2862150-2781 | 2862150 | merged.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2864100-7670 | 2864100 | merged.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 44.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 65.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | abstract_exact | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1975643-15349 | 1975643 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3539618 | col_h10_r0_p1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2151652 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 8.1 | last meaningful line 6.5 h ago (98/98 lines) | PROGRESS: computing (1.03 cores), quiet 6.51 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 8.0 | repair_Violations best 162030 last 162030 rows 97 | before-window best 4.01583e+06, window best 162030 | PROGRESS: repair_Violations improved 96.0 % in window |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 11.3 | grt_overflow best 0 last 778 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 8.3 | drt_violations best 302 last 302 rows 12 | before-window best 115056, window best 302 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 27.8 | last meaningful line 11.8 h ago (1394/2413 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 9.3 | drt_violations best 44 last 46 rows 54 | before-window best 201700, window best 44 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 20.9 | last meaningful line 0.2 h ago (1619/1619 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.9 | last meaningful line 9.3 h ago (324/350 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 11.1 | last meaningful line 10.8 h ago (10/10 lines) | PROGRESS: computing (0.97 cores), quiet 10.79 h < 12 h: silence is not a stall while the C |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

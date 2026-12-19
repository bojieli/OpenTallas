# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 16:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 61, 'NO-DATA': 22, 'KEEP': 15, 'PROGRESS': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 40.2 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 35.7 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 20.8 | drt_violations best 1499 last 3162 rows 30 | before-window best 1499, window best 3162 | NO-PROGRESS: drt_violations best 3162 vs 1499 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 39.6 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 7.0 | grt rounds 2 overflow 5:90017 -> 10:34258 | GRT-LABEL: DESIGN-FAIL: overflow 34258 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 59.6 | grt rounds 3 overflow 5:72738 -> 10:54348 -> 15:46501 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 10.2 | grt rounds 4 overflow 5:42253 -> 10:1360 -> 15:702 -> 20:655 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.3191 last 0.3191 rows 72 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1021443 | ot_s81sl_leaf__t29 | 5_2_route | 0.5 | last meaningful line 0.1 h ago (369/370 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-783282 | ot_s81sl_leaf__t7 | 5_1_grt | 0.6 | last meaningful line 0.5 h ago (361/1374 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.8 h ago (99/99 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 4.2 | last meaningful line 2.5 h ago (90/90 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-768419 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.1 | last meaningful line 1.0 h ago (94/94 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.1 | last meaningful line 0.5 h ago (95/95 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 4.1 | last meaningful line 2.5 h ago (83/83 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1040432 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dplneg-armA_t4att | dplneg-armA_t4att | neg | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dplneg-plain_t1 | dplneg-plain_t1 | neg | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dplneg-plain_t6 | dplneg-plain_t6 | neg | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3170125 | s2eco-dp_kv3_pv_v6n | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 4_1_cts | 6.6 | last meaningful line 2.0 h ago (6841/6841 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 6.4 | drt_violations best 232121 last 232121 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 5.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1121429-13061 | 1121429 | drc_t96 | 0.7 | last meaningful line 0.5 h ago (203/203 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-1296168-572 | 1296168 | run | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1767793-20970 | 1767793 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2038111-14099 | 2038111 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_1_grt | 2.4 | last meaningful line 0.7 h ago (1661/1667 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3273272 | kv3_pv_v1n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 5_2_route | 3.9 | drt_violations best 97916 last 97916 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3172518 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.3 | last meaningful line 0.2 h ago (286/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | 6_report | 4.0 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1866392 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 2.2 | last meaningful line 0.2 h ago (100/100 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 7.4 | last meaningful line 5.8 h ago (98/98 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 7.3 | repair_Violations best 177313 last 177313 rows 85 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 7.9 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3389394-0-check | ot-rb-3389394-0-check | check | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_coll_core-2410692 | s2eco-dp_coll_core | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2073242 | s2eco-dp_slw_su_c | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | so_2973537_pg_57191 | so_2973537_pg_57191 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_2976419_ff_99867 | so_2976419_ff_99867 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2976419_tt_99867 | so_2976419_tt_99867 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2976556_ff_1896 | so_2976556_ff_1896 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_2976556_tt_1896 | so_2976556_tt_1896 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_3040161_ff_50224 | so_3040161_ff_50224 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | so_3040161_tt_50224 | so_3040161_tt_50224 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-3550421 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.3 | overflow best 0.3193 last 0.3193 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_C-196456 | kv3_hub_C | 2_1_floorplan | 1.0 | last meaningful line 0.5 h ago (1431/1431 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_1_grt | 5.2 | last meaningful line 0.1 h ago (1614/1620 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-2798932 | kv3_pv_v2e | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | generate_abstract | 7.7 | last meaningful line 0.2 h ago (60/60 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 7.5 | drt_violations best 10459 last 10459 rows 3 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 9.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2549866-13735 | 2549866 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2373277_short_967b7099e8 | so_2373277_short_967b7099e8 | generate_abstract | 0.2 | last meaningful line 0.2 h ago (60/60 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2831095_ff_61107 | so_2831095_ff_61107 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2831095_tt_61107 | so_2831095_tt_61107 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | acl-1848610 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t5_att-489001 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (353/367 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 6.0 | last meaningful line 3.0 h ago (98/98 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_sc_v1__cl64543eaf__cl5e017c6f-1318445 | s2eco-dp_slw_sc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | amazing_yalow | amazing_yalow | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 9.5 | last meaningful line 0.1 h ago (6681/6681 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.5 | last meaningful line 0.5 h ago (366/1373 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.5 | last meaningful line 0.5 h ago (367/1374 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 4_1_cts | 9.4 | last meaningful line 0.5 h ago (7025/7025 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 5_1_grt | 9.4 | last meaningful line 1.3 h ago (419/1426 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 9.2 | last meaningful line 0.1 h ago (7735/7735 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 9.4 | last meaningful line 4.3 h ago (8370/8370 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 9.2 | last meaningful line 1.8 h ago (5971/5971 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 9.1 | last meaningful line 0.0 h ago (11064/11064 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 8.7 | last meaningful line 0.1 h ago (10981/10981 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 5.8 | drt_violations best 103702 last 103702 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 5.8 | last meaningful line 0.2 h ago (399/400 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_2_route | 5.3 | last meaningful line 0.2 h ago (385/386 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-328904 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-1221465 | dsdv_slice_iq_C__t1 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-3251477 | dsdv_slice_iq_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4ne-1033075 | kv3_pv_v4ne | 3_5_place_dp | 2.3 | last meaningful line 0.3 h ago (161/161 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-3136232 | kv3_pv_v6 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.8 | overflow best 0.1937 last 0.1937 rows 44 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 5.0 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | happy_khorana | happy_khorana | - | 3.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 4.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-876866 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3508762-26094 | 3508762 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3531875-11187 | 3531875 | deck_pin | 1.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-3544396-26868 | 3544396 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 43.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 64.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-172198 | col_h10_r0_p1__t1 | postplace_setup | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl911743eb-2151652 | col_h10_r0_p1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v3e-3201707 | kv3_pv_v3e | 5_1_grt | 1.3 | grt_overflow best 0 last 101 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 10.5 | grt_overflow best 0 last 778 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 27.0 | last meaningful line 11.0 h ago (1394/2411 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 8.5 | drt_violations best 49 last 49 rows 23 | before-window best 201700, window best 49 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 20.1 | last meaningful line 0.0 h ago (1615/1615 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 11.0 | last meaningful line 11.0 h ago (13/13 lines) | PROGRESS: computing (0.99 cores), quiet 11 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 10.4 | last meaningful line 10.0 h ago (10/10 lines) | PROGRESS: computing (0.98 cores), quiet 10.04 h < 12 h: silence is not a stall while the C |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-1654686 | ot_s81sl_leaf__t8 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

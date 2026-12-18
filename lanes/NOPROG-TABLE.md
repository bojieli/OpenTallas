# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 62, 'NO-DATA': 20, 'KEEP': 14, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 38.4 | last meaningful line 20.2 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 33.9 | last meaningful line 20.0 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 37.9 | last meaningful line 20.2 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 57.8 | grt rounds 3 overflow 5:72738 -> 10:54348 -> 15:46501 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 8.4 | grt rounds 4 overflow 5:42253 -> 10:1360 -> 15:702 -> 20:655 | GRT-LABEL: DESIGN-FAIL: overflow 1360 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pv_v3e-100528 | kv3_pv_v3e | 3_5_place_dp | 1.8 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | synth_odb_v | 1.0 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9991 last 0.9991 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.8 h ago (90/90 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-768419 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.4 | repair_Viol best 4777 last 4777 rows 1169 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 2.4 | last meaningful line 0.8 h ago (83/83 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1040432 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (641/641 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-2077822 | s2eco-dp_kv3_hub_Wo | - | 4.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-3170125 | s2eco-dp_kv3_pv_v6n | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.3 h ago (6841/6841 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3546619 | dsdv_slice_c1x_C__t1 | 5_2_route | 4.6 | last meaningful line 0.5 h ago (397/398 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dplhang2-t2neg | dplhang2-t2neg | - | 3.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2490399-8237 | 2490399 | drc_t96 | 0.5 | last meaningful line 0.3 h ago (224/224 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2501125-3903 | 2501125 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3242286-22612 | 3242286 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | t87resume-4070395 | t87resume | - | 4.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.6 | last meaningful line 3.0 h ago (289/298 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.3 | last meaningful line 2.8 h ago (290/299 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_C-1714646 | kv3_hub_C | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (414/428 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | 3_4_place_resized | 4.7 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-797296 | kv3_pv_v4ne | 5_1_grt | 2.0 | last meaningful line 0.5 h ago (359/1376 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-676876 | kv3_pv_v6 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (371/372 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_su_c-624699 | sle_su_c | 5_2_route | 2.3 | drt_violations best 89577 last 89577 rows 1 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-slw_stm_v1__cle34a73c3-708600 | slw_stm_v1 | 5_2_route | 2.1 | drt_violations best 6108 last 6108 rows 2 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-1866392 | svc_hi_dsdv_svc_rs__t3 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 5.6 | last meaningful line 4.0 h ago (98/98 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 5.5 | repair_Violations best 245092 last 245092 rows 55 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1905561 | svc_lo_dsdv_svc_rs__t7 | synth_odb_v | 0.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 6.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1966428-31714 | 1966428 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1977605-319 | 1977605 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_su_c__cl92142dac-2073242 | s2eco-dp_slw_su_c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1580268_ff_30805 | so_1580268_ff_30805 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1580268_tt_30805 | so_1580268_tt_30805 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 7.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Wi-4188296 | kv3_hub_Wi | 5_1_grt | 3.5 | last meaningful line 0.5 h ago (383/1394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_2_route | 5.9 | drt_violations best 106289 last 106289 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_2_route | 5.8 | drt_violations best 115056 last 115056 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 7.6 |  | NO-DATA: no log found |  |
| epyc7 | focused_liskov | focused_liskov | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 4.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 6.8 | drt_violations best 3932 last 3932 rows 5 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.2 | last meaningful line 1.3 h ago (98/98 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | so_111739_pg_76578 | so_111739_pg_76578 | pg_check | 0.9 | last meaningful line 0.3 h ago (52/52 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_410968_ff_82133 | so_410968_ff_82133 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_410968_tt_82133 | so_410968_tt_82133 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 4_1_cts | 7.7 | last meaningful line 0.0 h ago (6476/6476 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 4_1_cts | 7.8 | last meaningful line 0.0 h ago (5828/5828 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 4_1_cts | 7.8 | last meaningful line 0.1 h ago (5737/5737 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 7.7 | last meaningful line 0.1 h ago (101/101 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 4_1_cts | 7.6 | last meaningful line 0.1 h ago (6834/6834 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 4_1_cts | 7.4 | last meaningful line 0.0 h ago (7524/7524 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 4_1_cts | 7.7 | last meaningful line 2.5 h ago (8370/8370 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 5_1_grt | 7.4 | last meaningful line 1.3 h ago (401/1410 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 4_1_cts | 7.4 | last meaningful line 0.2 h ago (5971/5971 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 7.4 | last meaningful line 0.3 h ago (10852/10852 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 6.9 | last meaningful line 0.1 h ago (10631/10631 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-1909916 | kv3_pv_v2e | 5_2_route | 4.1 | last meaningful line 0.2 h ago (406/407 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-1977089 | kv3_pv_v3n | 5_2_route | 4.1 | last meaningful line 0.3 h ago (383/384 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-2825829 | kv3_pv_v3ne | 5_1_grt | 3.5 | last meaningful line 0.3 h ago (1473/1492 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | flamboyant_murdock | flamboyant_murdock | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | nostalgic_carver | nostalgic_carver | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2105233-10429 | 2105233 | drc_after | 0.0 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_1909263_ff_13249 | so_1909263_ff_13249 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_1909263_tt_13249 | so_1909263_tt_13249 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | vigorous_elbakyan | vigorous_elbakyan | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-1527763 | dsdv_slice_c1x_C__t9 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (1425/1426 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4ne-1033075 | kv3_pv_v4ne | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (463/463 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6-1034252 | kv3_pv_v6 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (470/470 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t72-3706528 | ot_s81sl_leaf__t72 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (377/1388 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-3705879 | ot_s81sl_leaf__t8 | 5_1_grt | 2.7 | last meaningful line 0.5 h ago (381/1394 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2535581 | svc_hi_dsdv_svc_pvso_entry__t2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-1872958 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.5 | last meaningful line 2.0 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t6-2298034 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.3 | last meaningful line 1.8 h ago (96/96 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | happy_khorana | happy_khorana | - | 1.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 2.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3278243-5306 | 3278243 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3280560-30391 | 3280560 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3293154-15864 | 3293154 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3296713-27573 | 3296713 | landing | 0.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 42.2 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 63.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2720379-30215 | 2720379 | merged_47 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 5_2_route | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-cbn_q00__cldbcda913-3640995 | cbn_q00 | 5_2_route | 2.8 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 5_1_grt | 8.8 | grt_overflow best 0 last 778 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 19.0 | drt_violations best 1499 last 3647 rows 28 | before-window best 1499, window best 1917 | PROGRESS: drt_violations: falling inside the active iteration (3647 -> 3488) |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 25.3 | last meaningful line 9.3 h ago (1394/2409 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 18.4 | last meaningful line 0.3 h ago (1557/1557 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 9.3 | last meaningful line 9.3 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 9.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 8.6 | last meaningful line 8.3 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 8.29 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

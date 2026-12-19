# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'YOUNG': 67, 'NO-DATA': 17, 'KEEP': 12, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2948820 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 17.5 | overflow best 0.2964 last 0.5805 rows 368 | before-window best 0.2978, window best 0.2964 | NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-LEAF-RTL decides; ne |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 54.9 | last meaningful line 20.4 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 17.0 | last meaningful line 15.5 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 18.9 | last meaningful line 17.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 16.9 | last meaningful line 15.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 15.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 18.9 | last meaningful line 17.3 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 22.1 | last meaningful line 20.0 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 54.4 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2630635 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 20.7 | last meaningful line 17.8 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 17.8 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 50.4 | last meaningful line 4.0 h ago (1393/2399 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-3311317-19181 | 3311317 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hub_Wo-331879 | s2eco-dp_kv3_hub_Wo | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3562697 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 2.2 | overflow best 0.652 last 0.6678 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3580734 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 2.2 | overflow best 0.652 last 0.6678 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dplneg2-gw_t1 | dplneg2-gw_t1 | neg | 2.2 | repair_Violations best 577370 last 577370 rows 67 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dplneg2-gw_t6 | dplneg2-gw_t6 | neg | 2.1 | repair_Violations best 427063 last 427063 rows 63 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dplneg2-lo_t2 | dplneg2-lo_t2 | neg | 1.0 | repair_Violations best 787482 last 787482 rows 21 | YOUNG: stage 1.0 h < 1 h |  |
| epyc13 | dplneg2-lo_t2_z | dplneg2-lo_t2_z | neg | 1.0 | repair_Violations best 758499 last 758499 rows 23 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dplneg2-lo_t3 | dplneg2-lo_t3 | neg | 0.9 | repair_Violations best 782417 last 782417 rows 21 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dplneg2-lo_t3_z | dplneg2-lo_t3_z | neg | 1.0 | repair_Violations best 761041 last 761041 rows 22 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dplneg2-old_t1 | dplneg2-old_t1 | neg | 1.1 | repair_Violations best 2.22253e+06 last 2.22253e+06 rows 27 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t1 | dplneg2-pl_t1 | neg | 1.0 | repair_Violations best 2.53365e+06 last 2.53365e+06 rows 27 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t1_z | dplneg2-pl_t1_z | neg | 1.0 | repair_Violations best 2.53365e+06 last 2.53365e+06 rows 27 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dplneg2-pl_t6_z | dplneg2-pl_t6_z | neg | 1.0 | repair_Violations best 2.02806e+06 last 2.02806e+06 rows 26 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvhubc-hold-hubc-pt-e13 | kvhubc-hold-hubc-pt-e13 | hold | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-1477637-3385 | 1477637 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_3745996_pg_32447 | so_3745996_pg_32447 | pg_check | 0.9 | last meaningful line 0.5 h ago (52/52 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-3210270 | kv3_pv_v2ne | 3_5_place_dp | 2.1 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 4.4 | drt_violations best 130706 last 130706 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t7-3083385 | ot_s81sl_leaf__t7 | 3_3_place_gp | 2.3 | last meaningful line 2.0 h ago (287/287 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3332887 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.9 | overflow best 0.4741 last 0.4741 rows 35 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | lucid_cray | lucid_cray | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-335187-0-check | ot-rb-335187-0-check | check | 0.3 | last meaningful line 0.0 h ago (238/238 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | ot-rb-3439949-0-check | ot-rb-3439949-0-check | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3612574-0-check | ot-rb-3612574-0-check | check | 1.6 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | ot-rb-3738366-0-check | ot-rb-3738366-0-check | check | 1.4 | last meaningful line 0.0 h ago (342/342 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | ot-rb-4089164-0-check | ot-rb-4089164-0-check | check | 0.9 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1512618-29181 | 1512618 | - | 11.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2967822-2429 | 2967822 | route | 2.4 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2968569-18753 | 2968569 | route | 2.4 | last meaningful line 0.2 h ago (504/504 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2969482-13875 | 2969482 | route | 2.4 | last meaningful line 0.0 h ago (479/479 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3084747-12920 | 3084747 | route | 2.3 | last meaningful line 0.1 h ago (417/417 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-3112360-19005 | 3112360 | run | 2.2 | last meaningful line 2.1 h ago (3/3 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-3234198-31082 | 3234198 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3234597-23204 | 3234597 | run | 2.1 | last meaningful line 2.0 h ago (3/3 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-3516383-26381 | 3516383 | route | 1.7 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-540439-575 | 540439 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3865344_ff_46712 | so_3865344_ff_46712 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | so_3865344_tt_46712 | so_3865344_tt_46712 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | so_556271_ff_82043 | so_556271_ff_82043 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_556271_tt_82043 | so_556271_tt_82043 | sta | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t3-1373564 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-300913 | kv3_hub_Wi | 2_1_floorplan | 0.8 | last meaningful line 0.2 h ago (1422/1422 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-4094463 | kv3_hub_Wi | 2_1_floorplan | 1.1 | last meaningful line 0.5 h ago (1422/1422 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-365517 | kv3_pv_v2e | 5_2_route | 4.3 | drt_violations best 114370 last 114370 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1005752 | kv3_pv_v4n | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (76/76 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 1.6 | last meaningful line 1.0 h ago (8595/8595 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3126827-15940 | 3126827 | route | 1.7 | last meaningful line 0.0 h ago (469/469 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3146205-8542 | 3146205 | route | 1.7 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-3316469-32590 | 3316469 | route | 1.6 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3681127-26819 | 3681127 | route | 1.4 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-3797156-1114 | 3797156 | route | 1.3 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3836155-26025 | 3836155 | route | 1.3 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3886218-18357 | 3886218 | route | 1.2 | last meaningful line 0.1 h ago (461/461 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-4159993-10806 | 4159993 | route | 1.1 | last meaningful line 0.2 h ago (414/414 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v3e-4173868 | s2eco-dp_kv3_pv_v3e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v4n-947866 | s2eco-dp_kv3_pv_v4n | - | 3.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2090587_short_ebb81c9c6e | so_2090587_short_ebb81c9c6e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | compassionate_wright | compassionate_wright | eco_f1 | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1184635 | s2eco-dp_kv3_pv_v3n | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-58156 | s2eco-dp_kv3_pv_v3ne | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_628677_ff_91892 | so_628677_ff_91892 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_628677_tt_91892 | so_628677_tt_91892 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_792773_ff_57480 | so_792773_ff_57480 | stage2_queue.signoff-census | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_792773_tt_57480 | so_792773_tt_57480 | stage2_queue.signoff-census | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-44946 | acl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-4033153 | dsdv_slice_c1x_C__t1 | 2_1_floorplan | 1.8 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-3981949 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2318687 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-2261840 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.3 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2374900 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 1.8 | repair_Remaining best 278194 last 278194 rows 133 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-3576192 | dsdv_slice_kv512_C__t1 | 2_2_floorplan_macro | 0.5 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-4063940 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-1259894 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.4 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-4141260 | s2eco-dp_hd_lep0N | - | 8.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1368897-31434 | 1368897 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-895884 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-3421501 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 1.5 |  | KEEP: t6_live/m11	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 live-plan regen M11 meas |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 58.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 79.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_2_route | 24.9 |  | KEEP: c1x_t6.m11eol	S81-DSDV-PREFLOOR	COORD 12-19 order (1): t6 M11 + 11-30 xrt1 swap  |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-sle_su_c-1296625 | sle_su_c | 5_2_route | 11.9 | drt_violations best 55 last 55 rows 12 | before-window best 293243, window best 55 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1901431 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 14.1 | drt_violations best 29 last 29 rows 50 | before-window best 4009, window best 29 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc9 | otc-3088976-12572 | 3088976 | s2close.queue | 6.7 | last meaningful line 6.5 h ago (193/193 lines) | PROGRESS: computing (1 cores), quiet 6.5 h < 12 h: silence is not a stall while the CPU wo |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

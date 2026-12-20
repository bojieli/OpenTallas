# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'GRT-LABEL': 2, 'NO-DATA': 26, 'YOUNG': 36, 'KEEP': 52, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 49.0 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 50.9 | last meaningful line 20.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 48.9 | last meaningful line 20.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 50.9 | last meaningful line 20.4 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-1286626-3862 | 1286626 | run | 17.5 | last meaningful line 17.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 17.5 | last meaningful line 17.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 17.5 | last meaningful line 17.3 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 33.6 | last meaningful line 27.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 27.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 27.9 | last meaningful line 22.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 13.6 | last meaningful line 13.5 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 13.5 h | REPORT-ONLY: lane-own kit (SIGNOFF-CENSUS decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-776188 | dsdv_slice_c1x_C__t3 | 5_1_grt | 5.0 | grt rounds 11 overflow 5:28696 -> 6:24534 -> 7:22058 -> 8:24341 -> 9:21461 -> 10:20402 | GRT-LABEL: DESIGN-FAIL: overflow 20402 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 30.5 | grt rounds 17 overflow 11:29032 -> 12:31465 -> 13:29561 -> 14:29237 -> 15:28484 -> 16:28409 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2860763 | dsdv_slice_c3x_C__t1 | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (9311/9311 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3168159 | dsdv_slice_iq_C__t1 | 4_1_cts | 6.4 | last meaningful line 0.5 h ago (9301/9301 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 4_1_cts | 20.0 | last meaningful line 0.2 h ago (19923/19923 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 19.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v6-1105013 | s2eco-dp_kv3_hgi_v6 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4ne-41169 | s2eco-dp_kv3_pv_v4ne | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-626241 | s2eco-dp_ot_s81sl_leaf__t7 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | pv14-v1n-m11-capacity-376319 | pv14-v1n-m11-capacity | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (400/416 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-2388608 | bk_sel__t2 | 5_2_route | 4.7 | last meaningful line 0.3 h ago (395/396 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 6.8 | drt_violations best 8739 last 8739 rows 3 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1865659 | dsdv_slice_c1x_C__t1 | abstract_exact | 12.2 | last meaningful line 1.9 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-168802 | ot_s81sl_leaf__t72 | 5_2_route | 3.7 | drt_violations best 116215 last 116215 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1615017 | ot_s81sl_leaf__t8 | abstract_exact | 8.6 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2746357 | ot_s81sl_leaf__t8 | abstract_exact_cuts | 7.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.2 | last meaningful line 0.5 h ago (1408/1412 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-2310882-24119 | 2310882 | shorts | 1.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-379719-1358 | 379719 | abstract_exact_cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 10.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-4043088-15269 | 4043088 | abstract_exact | 0.3 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-663023 | dsdv_slice_c1x_C__t4 | 5_1_grt | 5.1 | last meaningful line 2.3 h ago (364/1385 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2-218266 | kv3_pv_v2 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-3720264 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 1.1 | repair_Remaining best 367631 last 367631 rows 71 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2007407 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.3 | last meaningful line 1.8 h ago (1399/2408 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 33.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-280885-11313 | 280885 | scan | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2427031-7009 | 2427031 | stage2_queue.signoff-census | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1303810 | s2eco-dp_kv3_pc_v1 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v2e-1104857 | s2eco-dp_kv3_pv_v2e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_4032465_ff_65449 | so_4032465_ff_65449 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | so_4032465_tt_65449 | so_4032465_tt_65449 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-coll_ftm-947884 | coll_ftm | 5_2_route | 2.1 | drt_violations best 12039 last 12039 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-1573199 | hd_tile | abstract_exact_cuts | 1.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1722931 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 4.1 | last meaningful line 0.8 h ago (368/1383 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1892042-27765 | 1892042 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-459987-3960 | 459987 | route | 4.3 | last meaningful line 0.2 h ago (569/569 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-580669-3031 | 580669 | stage2_queue.signoff-census | 2.3 | last meaningful line 2.3 h ago (13/13 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_coll_ftm-2876109 | s2eco-dp_coll_ftm | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_io_ft-3262704 | s2eco-dp_kv3_io_ft | s2close.queue | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3361513_short_7466dfaf1f | so_3361513_short_7466dfaf1f | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_3517634_short_e6ecfb11da | so_3517634_short_e6ecfb11da | abstract_exact_cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3105606 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 5.3 | last meaningful line 0.5 h ago (2510/3517 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3847568 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.5 | last meaningful line 0.3 h ago (400/402 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-782072 | svc_lo_dsdv_svc_rs__t7 | port_bind | 0.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1025623-6216 | 1025623 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1660860 | s2eco-dp_kv3_pv_v3n | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-2792932 | s2eco-dp_kv3_pv_v3ne | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v5n-546480 | s2eco-dp_kv3_pv_v5n | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-3565267 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 28.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-1801809 | s2eco-dp_kv3_pc_v1 | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3859663 | s2eco-dp_ot_s81sl_leaf__t15 | - | 4.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-167006 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2437316 | s2eco-dp_ot_s81sl_leaf__t5 | - | 5.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-132756 | s2eco-dp_ot_s81sl_leaf__t61 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (65/65 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-667693 | col_h10_r0_p1__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1417623 | col_h10_r0_p1__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-938377 | col_h10_r0_p1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1490801-14752 | 1490801 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1805376-14968 | 1805376 | merged_4 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 111.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-2067641 | s2eco-dp_col_h10_r0_p4__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-4186479 | s2eco-dp_col_h10_r0_p4__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2902167 | s2eco-dp_col_h10_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1499159 | s2eco-dp_col_h10_r2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-4032377 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-212037 | s2eco-dp_col_h9_r0_p4__t1 | - | 8.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-19505 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv7808008f-1928624 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-126368 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-1654079 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-3166080 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-1298792 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-2903873 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-3029016 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-3760319 | s2eco-dp_col_h9_r1__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-3826296 | s2eco-dp_col_h9_r1__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2977286 | s2eco-dp_col_h10_r0_p1__t1 | - | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1985515-11521 | 1985515 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2093085-7521 | 2093085 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1855345 | s2eco-dp_col_h10_r1__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-1525591 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3018189 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-1572920 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 21.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-3286919 | s2eco-dp_col_h9_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-83354 | s2eco-dp_col_h9_r1__t1 | - | 6.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-232933 | s2eco-dp_col_h9_r1__t1 | - | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-892241 | s2eco-dp_col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3418957 | s2eco-dp_col_h9_r2__t1 | - | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-956851 | s2eco-dp_col_h9_r2__t1 | - | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-3980398 | s2eco-dp_col_h9_r2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1094070_short_c1a0190d7e | so_1094070_short_c1a0190d7e | scan | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2134119_ff_59087 | so_2134119_ff_59087 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2134119_tt_59087 | so_2134119_tt_59087 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2282572_ff_71862 | so_2282572_ff_71862 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2282572_tt_71862 | so_2282572_tt_71862 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 19.2 | last meaningful line 1.3 h ago (12440/12440 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 9.4 | last meaningful line 0.2 h ago (152/152 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 6.6 | last meaningful line 3.0 h ago (256/256 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 9.0 | last meaningful line 0.7 h ago (424/425 lines) | PROGRESS: log still growing |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 6.4 | last meaningful line 6.0 h ago (40/41 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 17.7 | last meaningful line 8.0 h ago (1409/2424 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2148448 | dsdv_slice_c1x_C__t6 | 5_1_grt | 6.5 | grt_overflow best 0 last 530 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

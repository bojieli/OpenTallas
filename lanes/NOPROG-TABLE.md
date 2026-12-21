# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 16:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 11, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'NO-DATA': 19, 'YOUNG': 28, 'KEEP': 47, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 49.7 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 51.7 | last meaningful line 20.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 49.6 | last meaningful line 20.3 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 51.7 | last meaningful line 20.4 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 7.6 | drt_violations best 2187 last 2187 rows 9 | R5 iteration 5 report: 3190 of 3198 markers inside one 100 um box at x2300 y | DRT-BOX-STALL: iteration 5 report: 3190 of 3198 markers inside one 100 um box at x2300 y350 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1286626-3862 | 1286626 | run | 18.2 | last meaningful line 18.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 18.2 | last meaningful line 18.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 18.2 | last meaningful line 18.1 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 18.1 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 34.3 | last meaningful line 27.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 27.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 28.7 | last meaningful line 22.9 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-1307977 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 14.3 | last meaningful line 14.3 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (SIGNOFF-CENSUS decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-663023 | dsdv_slice_c1x_C__t4 | 5_1_grt | 5.9 | grt rounds 11 overflow 5:655054 -> 6:535988 -> 7:490701 -> 8:410784 -> 9:351385 -> 10:324959 | GRT-LABEL: DESIGN-FAIL: overflow 324959 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 31.2 | grt rounds 17 overflow 11:29032 -> 12:31465 -> 13:29561 -> 14:29237 -> 15:28484 -> 16:28409 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-2860763 | dsdv_slice_c3x_C__t1 | 4_1_cts | 7.2 | last meaningful line 0.1 h ago (9506/9506 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3168159 | dsdv_slice_iq_C__t1 | 4_1_cts | 7.1 | last meaningful line 0.0 h ago (9689/9689 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 4_1_cts | 20.8 | last meaningful line 0.8 h ago (19923/19923 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 20.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v6-1105013 | s2eco-dp_kv3_hgi_v6 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4ne-41169 | s2eco-dp_kv3_pv_v4ne | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-626241 | s2eco-dp_ot_s81sl_leaf__t7 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | pv14-v1n-m11-capacity-376319 | pv14-v1n-m11-capacity | capacity | 2.2 | last meaningful line 0.1 h ago (1425/1426 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-bk_sel__t2-2388608 | bk_sel__t2 | 5_2_route | 5.5 | drt_violations best 82443 last 82443 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1865659 | dsdv_slice_c1x_C__t1 | abstract_exact | 13.0 | last meaningful line 2.6 h ago (9/9 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t72-168802 | ot_s81sl_leaf__t72 | 5_2_route | 4.4 | drt_violations best 116215 last 116215 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1615017 | ot_s81sl_leaf__t8 | abstract_exact | 9.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-2746357 | ot_s81sl_leaf__t8 | stage1 | 8.4 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 9.0 | last meaningful line 1.3 h ago (1408/2415 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 11.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v2-218266 | kv3_pv_v2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t3-3720264 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2007407 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.1 | last meaningful line 2.5 h ago (1399/2410 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 34.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-2427031-7009 | 2427031 | stage2_queue.signoff-census | 0.8 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1303810 | s2eco-dp_kv3_pc_v1 | - | 6.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v2e-1104857 | s2eco-dp_kv3_pv_v2e | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | so_4032465_pg_65449 | so_4032465_pg_65449 | pg_check | 0.2 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3575896 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (14064/14064 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | hq147_2697219_ff | hq147_2697219_ff | signoff | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1892042-27765 | 1892042 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-459987-3960 | 459987 | route | 5.1 | last meaningful line 0.1 h ago (623/623 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-580669-3031 | 580669 | stage2_queue.signoff-census | 3.1 | last meaningful line 3.0 h ago (13/13 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3105606 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 6.1 | last meaningful line 1.2 h ago (2510/3523 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3847568 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 5.3 | last meaningful line 1.0 h ago (400/1407 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-782072 | svc_lo_dsdv_svc_rs__t7 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1660860 | s2eco-dp_kv3_pv_v3n | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v5n-546480 | s2eco-dp_kv3_pv_v5n | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 28.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-1801809 | s2eco-dp_kv3_pc_v1 | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3859663 | s2eco-dp_ot_s81sl_leaf__t15 | - | 5.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-167006 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 3.8 | last meaningful line 3.8 h ago (37/37 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2437316 | s2eco-dp_ot_s81sl_leaf__t5 | - | 6.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-132756 | s2eco-dp_ot_s81sl_leaf__t61 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (65/65 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-667693 | col_h10_r0_p1__t1 | 5_2_route | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-1417623 | col_h10_r0_p1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl911743eb-938377 | col_h10_r0_p1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 112.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-2067641 | s2eco-dp_col_h10_r0_p4__t1 | - | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-4186479 | s2eco-dp_col_h10_r0_p4__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-2902167 | s2eco-dp_col_h10_r2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1499159 | s2eco-dp_col_h10_r2__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-4032377 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-19505 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv7808008f-1928624 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-126368 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-1654079 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-3166080 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-1298792 | s2eco-dp_col_h9_r0_p6__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-2903873 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvea45abf3-3029016 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv36da905c-3760319 | s2eco-dp_col_h9_r1__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd-3826296 | s2eco-dp_col_h9_r1__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3270673_pg_77619 | so_3270673_pg_77619 | pg_check | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1102009_ff_60151 | so_1102009_ff_60151 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1102009_tt_60151 | so_1102009_tt_60151 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1985515-11521 | 1985515 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2684443-32193 | 2684443 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1855345 | s2eco-dp_col_h10_r1__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-1525591 | s2eco-dp_col_h9_r0_p1__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3018189 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-1572920 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 22.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-3286919 | s2eco-dp_col_h9_r1__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-83354 | s2eco-dp_col_h9_r1__t1 | - | 7.4 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-892241 | s2eco-dp_col_h9_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 8.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3418957 | s2eco-dp_col_h9_r2__t1 | - | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-956851 | s2eco-dp_col_h9_r2__t1 | - | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-3980398 | s2eco-dp_col_h9_r2__t1 | - | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3837469_ff_19151 | so_3837469_ff_19151 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3837469_tt_19151 | so_3837469_tt_19151 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 19.9 | last meaningful line 2.0 h ago (12440/12440 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 10.1 | last meaningful line 0.0 h ago (248/248 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 7.3 | last meaningful line 0.3 h ago (283/283 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 9.7 | last meaningful line 1.5 h ago (424/425 lines) | PROGRESS: log still growing |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 7.1 | last meaningful line 6.8 h ago (40/41 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 18.5 | last meaningful line 8.8 h ago (1409/2424 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

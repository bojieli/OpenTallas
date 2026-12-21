# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-20 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 23, 'YOUNG': 11, 'KEEP': 34, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 55.0 | last meaningful line 20.3 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 56.9 | last meaningful line 20.4 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 56.9 | last meaningful line 20.4 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 12.8 | drt_violations best 1270 last 3688 rows 19 | before-window best 8739, window best 1270 | R5 iteration 15 report: 1336 of | DRT-BOX-STALL: iteration 15 report: 1336 of 1336 markers inside one 100 um box at x2300 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1286626-3862 | 1286626 | run | 23.5 | last meaningful line 21.2 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 23.5 | last meaningful line 21.2 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 23.5 | last meaningful line 21.2 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 21.2 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 39.6 | last meaningful line 27.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 27.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 33.9 | last meaningful line 24.6 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 24.6 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 36.5 | grt rounds 19 overflow 13:29561 -> 14:29237 -> 15:28484 -> 16:28409 -> 17:27423 -> 18:26980 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | - | 11.4 |  | NO-DATA: no log found |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | postplace_setup | 12.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_1_grt | 26.0 | last meaningful line 1.3 h ago (1655/1661 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 25.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v6-212122 | s2eco-dp_kv3_hgi_v6 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 9.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-3872487 | s2eco-dp_ot_s81sl_leaf__t7 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 15.4 | last meaningful line 1.8 h ago (1407/2414 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-2608412-18398 | 2608412 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 16.4 |  | NO-DATA: no log found |  |
| epyc13 | so_2428756_ff_86385 | so_2428756_ff_86385 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2428756_tt_86385 | so_2428756_tt_86385 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v2-218266 | kv3_pv_v2 | 5_2_route | 6.1 | drt_violations best 15120 last 15120 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 39.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-2422795 | s2eco-dp_ot_s81sl_leaf__t2 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc7 | so_495399_pg_1705 | so_495399_pg_1705 | pg_check | 0.3 | last meaningful line 0.2 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-3575896 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 6.0 | last meaningful line 4.3 h ago (1403/2418 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3099702 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 3.7 | last meaningful line 2.0 h ago (1334/2351 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-571255 | s2eco-dp_kv3_pv_v3n | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 34.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-1801809 | s2eco-dp_kv3_pc_v1 | - | 9.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-1046417 | s2eco-dp_ot_s81sl_leaf__t15 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2437316 | s2eco-dp_ot_s81sl_leaf__t5 | - | 11.7 |  | NO-DATA: no log found |  |
| intel2 | so_1331807_ff_73690 | so_1331807_ff_73690 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_1331807_tt_73690 | so_1331807_tt_73690 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-667693 | col_h10_r0_p1__t1 | abstract_exact | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2638541-30077 | 2638541 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 117.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-3276379 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-2632651 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-724906 | s2eco-dp_col_h10_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-4032377 | s2eco-dp_col_h9_r0_p2__t1 | - | 9.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-2729768 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv9da72aa7-3474669 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvb38a9d6c-1292452 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2468950_short_1009b0894d | so_2468950_short_1009b0894d | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_3239277_pg_3915 | so_3239277_pg_3915 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-187373 | s2eco-dp_col_h10_r0_p1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1800610-21992 | 1800610 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1855345 | s2eco-dp_col_h10_r1__t1 | - | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-2023868 | s2eco-dp_col_h10_r1__t1 | - | 13.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-2381973 | s2eco-dp_col_h10_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-1525591 | s2eco-dp_col_h9_r0_p1__t1 | - | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3018189 | s2eco-dp_col_h9_r0_p2__t1 | - | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-1572920 | s2eco-dp_col_h9_r0_p6__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-3286919 | s2eco-dp_col_h9_r1__t1 | - | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv48cfde67-3567515 | s2eco-dp_col_h9_r1__t1 | - | 2.7 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-1417162 | s2eco-dp_col_h9_r1__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-892241 | s2eco-dp_col_h9_r2__t1 | - | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-1985416 | s2eco-dp_col_h9_r2__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2061140 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 14.2 | last meaningful line 6.5 h ago (1408/2425 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 12.6 | last meaningful line 4.5 h ago (346/346 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 15.0 | drt_violations best 127442 last 127442 rows 1 | before-window best 127442, window best 127442 | PROGRESS: drt_violations: active iteration at 90325 < best completed total 127442 (in-iter |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 12.4 | last meaningful line 4.0 h ago (44/45 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 23.7 | last meaningful line 14.0 h ago (1409/2428 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | otc-1892042-27765 | 1892042 | s2close.queue | 7.4 | last meaningful line 7.3 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.29 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-167006 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 9.1 | last meaningful line 9.0 h ago (37/37 lines) | PROGRESS: computing (8.91 cores), quiet 9 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

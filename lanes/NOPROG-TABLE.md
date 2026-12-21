# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 04:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 33, 'NO-DATA': 20, 'KEEP': 25, 'PROGRESS': 12, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 19.6 | drt_violations best 1270 last 13118 rows 26 | before-window best 1270, window best 2254 | R5 iteration 25 report: 13118  | DRT-BOX-STALL: iteration 25 report: 13118 of 13118 markers inside one 100 um box at x2300 y350  | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1286626-3862 | 1286626 | run | 30.2 | last meaningful line 23.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 30.2 | last meaningful line 23.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 30.2 | last meaningful line 23.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 46.1 | last meaningful line 28.5 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | launch | 19.1 | last meaningful line 16.4 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 16.4 h | REPORT-ONLY: lane-own kit (CODEX-SVCLO-1220 decide |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.2 | grt rounds 2 overflow 5:97336 -> 10:52961 | GRT-LABEL: DESIGN-FAIL: overflow 52961 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 18.2 | last meaningful line 5.0 h ago (361/1376 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 4_1_cts | 4.1 | last meaningful line 0.0 h ago (9363/9363 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_2_route | 32.8 | drt_violations best 147986 last 147986 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2547605 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 6.0 | last meaningful line 5.0 h ago (361/1376 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3563879 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.8 | last meaningful line 2.2 h ago (1513/2522 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 32.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | run2 | 5.3 | last meaningful line 4.7 h ago (5/5 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 16.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3610852 | ot_s81sl_leaf__t8 | stage1 | 5.9 | last meaningful line 0.6 h ago (2/2 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2070514-28230 | 2070514 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2207024-24333 | 2207024 | deck_pin | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2436114-32218 | 2436114 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 23.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2209972_ff_40002 | so_2209972_ff_40002 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2209972_tt_40002 | so_2209972_tt_40002 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 3.7 | last meaningful line 0.0 h ago (1153/1153 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 46.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-631692-4795 | 631692 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_674284_short_bf5df02329 | so_674284_short_bf5df02329 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-865876 | svc_hi_dsdv_svc_rs__t5 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.4719 last 0.4719 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc7 | qc326-hold-eco522 | qc326-hold-eco522 | route | 1.5 | last meaningful line 0.2 h ago (543/543 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | so_3263790_pg_15586 | so_3263790_pg_15586 | pg_check | 0.4 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-129751 | bk_sel__t2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-3898296 | bk_sel__t2 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (389/390 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_iq_C__t1-476089 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-1102468 | hd_tile | 5_1_grt | 0.1 | last meaningful line 0.1 h ago (290/1313 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-2363020 | hd_tile | 5_2_route | 0.8 | drt_violations best 17018 last 17018 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-hd_turn_a-1601208 | hd_turn_a | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-272666-1-seed.drc | ot-rb-272666-1-seed.drc | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1314198-881 | 1314198 | check | 0.1 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc9 | codex-svclo-se7 | codex-svclo-se7 | 3_5_place_dp | 1.2 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 7.9 | last meaningful line 5.3 h ago (1549/2564 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | ot-rb-1312215-0-check | ot-rb-1312215-0-check | check | 0.3 | last meaningful line 0.1 h ago (21392/21392 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-1480322-26776 | 1480322 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-8907 | s2eco-dp_kv3_pv_v3n | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1185490_ff_20164 | so_1185490_ff_20164 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_1185490_tt_20164 | so_1185490_tt_20164 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 40.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 8.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 3.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-930366 | s2eco-dp_ot_s81sl_leaf__t61 | - | 5.1 |  | NO-DATA: no log found |  |
| intel2 | so_1097879_pg_8612 | so_1097879_pg_8612 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_3615810_short_57cf352e62 | so_3615810_short_57cf352e62 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2043987-12747 | 2043987 | macros_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 124.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-1191376-18352 | 1191376 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-758739 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-848648 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-536875 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3528254 | s2eco-dp_col_h10_r1__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-2381973 | s2eco-dp_col_h10_r1__t1 | - | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-2469989 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1232951 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-4092029 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-2752208 | s2eco-dp_col_h9_r1__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-179686 | s2eco-dp_col_h9_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 19.5 | last meaningful line 5.7 h ago (1513/2522 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 22.1 | last meaningful line 8.5 h ago (1407/2422 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 19.3 | last meaningful line 11.3 h ago (346/346 lines) | PROGRESS: computing (1 cores), quiet 11.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 21.5 | drt_violations best 4 last 4 rows 48 | before-window best 127442, window best 4 | END-EARLY: flat low plateau at 4 violations: would end early (report mode) |  |

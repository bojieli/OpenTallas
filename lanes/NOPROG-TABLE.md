# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 35, 'NO-DATA': 23, 'KEEP': 28, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 17.8 | drt_violations best 1270 last 2362 rows 24 | before-window best 1270, window best 2362 | NO-PROGRESS: drt_violations best 2362 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc14 | otc-1286626-3862 | 1286626 | run | 28.5 | last meaningful line 22.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 28.5 | last meaningful line 22.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 28.5 | last meaningful line 22.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 44.6 | last meaningful line 28.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 16.4 | last meaningful line 3.3 h ago (361/1374 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 17.7 | last meaningful line 4.0 h ago (1513/1517 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_2_route | 31.0 | drt_violations best 147986 last 147986 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2547605 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.3 | last meaningful line 3.3 h ago (361/1374 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3563879 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (1513/1517 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 30.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | parent | 3.5 | last meaningful line 1.7 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | otc-631891-4377 | 631891 | route | 0.2 | last meaningful line 0.0 h ago (361/361 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 14.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-3872487 | s2eco-dp_ot_s81sl_leaf__t7 | - | 8.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v7-4016391 | kv3_hgi_v7 | 5_3_fillcell | 3.8 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3610852 | ot_s81sl_leaf__t8 | 5_2_route | 4.2 | drt_violations best 811 last 811 rows 4 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 1.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3256431-24273 | 3256431 | landing | 1.0 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3262805-21776 | 3262805 | macros_only_2 | 1.0 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 21.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1217348_pg_93068 | so_1217348_pg_93068 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-1383481 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (375/379 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.0 h ago (926/926 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-2622072 | ot_s81sl_leaf__t72 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (1387/2406 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.4 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 44.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3695933-0-check | ot-rb-3695933-0-check | check | 0.0 | last meaningful line 0.0 h ago (4082/4082 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2762848-32541 | 2762848 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3696142-15160 | 3696142 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2060847-16380 | 2060847 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1964584 | s2eco-dp_kv3_pc_v1 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc7 | qc326-hold-eco522 | qc326-hold-eco522 | route | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-3898296 | bk_sel__t2 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_iq_C__t1-476089 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9976 last 0.9976 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-hd_tile-3795189 | hd_tile | 6_report | 1.0 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-590070 | hd_tile | 5_2_route | 0.3 | last meaningful line 0.0 h ago (300/301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-G | closure-svc-lo-probe-G | grt | 3.5 | last meaningful line 0.6 h ago (56/57 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3853360 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.3 | last meaningful line 2.0 h ago (355/1376 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3868971 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 3.3 | last meaningful line 1.8 h ago (357/1378 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3340009 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.0 | last meaningful line 1.3 h ago (436/1449 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 6.1 | last meaningful line 3.5 h ago (1549/2560 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-10064-5058 | 10064 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-19432-18383 | 19432 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-4057383-27077 | 4057383 | route | 0.2 | last meaningful line 0.1 h ago (385/385 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-cbx_q10__cl94a12200_h-2953510 | s2eco-cbx_q10 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-3745288 | s2eco-dp_kv3_pv_v3ne | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 39.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 6.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-1895567 | s2eco-dp_ot_s81sl_leaf__t5 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-930366 | s2eco-dp_ot_s81sl_leaf__t61 | - | 3.3 |  | NO-DATA: no log found |  |
| intel2 | so_1097879_ff_8612 | so_1097879_ff_8612 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_1097879_tt_8612 | so_1097879_tt_8612 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3228402-32162 | 3228402 | merged_13 | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 122.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-3337772 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-232414 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-273412 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-605179 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_1767699_pg_98777 | so_1767699_pg_98777 | pg_check | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-187373 | s2eco-dp_col_h10_r0_p1__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-2470628-26334 | 2470628 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3529782-23518 | 3529782 | s2close.queue | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-3809375 | s2eco-dp_col_h10_r1__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-2381973 | s2eco-dp_col_h10_r1__t1 | - | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-4092029 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-2752208 | s2eco-dp_col_h9_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-179686 | s2eco-dp_col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2413078_short_1bce683ee0 | so_2413078_short_1bce683ee0 | scan | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 20.4 | last meaningful line 6.8 h ago (1407/2420 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 17.6 | last meaningful line 9.5 h ago (346/346 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 20.0 | drt_violations best 5 last 5 rows 25 | before-window best 127442, window best 5 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 17.4 | last meaningful line 6.0 h ago (46/47 lines) | PROGRESS: computing (1 cores), quiet 6 h < 12 h: silence is not a stall while the CPU work |  |
| epyc8 | klegacy-ot_s81sl_xrt1_rf1-40440 | ot_s81sl_xrt1_rf1 | 4_1_cts | 0.7 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

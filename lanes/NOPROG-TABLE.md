# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 02:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 34, 'NO-DATA': 24, 'KEEP': 28, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 18.1 | drt_violations best 1270 last 2362 rows 24 | before-window best 1270, window best 2362 | NO-PROGRESS: drt_violations best 2362 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc14 | otc-1286626-3862 | 1286626 | run | 28.7 | last meaningful line 22.9 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 28.7 | last meaningful line 22.9 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 28.7 | last meaningful line 22.9 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 44.8 | last meaningful line 28.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3853360 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.6 | grt rounds 11 overflow 5:226045 -> 6:116158 -> 7:80039 -> 8:10507 -> 9:8520 -> 10:7606 | GRT-LABEL: DESIGN-FAIL: overflow 7606 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 16.7 | last meaningful line 3.5 h ago (361/1374 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 18.0 | last meaningful line 4.2 h ago (1513/1517 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_2_route | 31.3 | drt_violations best 147986 last 147986 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2547605 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 4.5 | last meaningful line 3.5 h ago (361/1374 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3563879 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 1.3 | last meaningful line 0.7 h ago (1513/1517 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 31.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | parent_only_0 | 3.8 | last meaningful line 0.2 h ago (1993/1993 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-631891-4377 | 631891 | route | 0.4 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-941599-4375 | 941599 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 14.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-3872487 | s2eco-dp_ot_s81sl_leaf__t7 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v7-4016391 | kv3_hgi_v7 | generate_abstract | 4.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3610852 | ot_s81sl_leaf__t8 | 6_report | 4.4 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3256431-24273 | 3256431 | deck_pin | 1.2 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3262805-21776 | 3262805 | merged_1 | 1.2 | last meaningful line 0.0 h ago (404/404 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 21.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-453789-14454 | 453789 | check | 0.1 | last meaningful line 0.1 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_1217348_pg_93068 | so_1217348_pg_93068 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_620569_short_57f831116c | so_620569_short_57f831116c | generate_abstract | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-1383481 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.2 | last meaningful line 0.3 h ago (375/1384 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.0 h ago (962/962 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 45.1 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3695933-0-check | ot-rb-3695933-0-check | check | 0.3 | last meaningful line 0.0 h ago (4221/4221 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2762848-32541 | 2762848 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3696142-15160 | 3696142 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1964584 | s2eco-dp_kv3_pc_v1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 7.7 |  | NO-DATA: no log found |  |
| epyc7 | qc326-hold-eco522 | qc326-hold-eco522 | route | 0.3 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_2072337_ff_95649 | so_2072337_ff_95649 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2072337_tt_95649 | so_2072337_tt_95649 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-bk_sel__t2-3898296 | bk_sel__t2 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (361/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_iq_C__t1-476089 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-590070 | hd_tile | 5_2_route | 0.6 | drt_violations best 16893 last 16893 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | otc-1114060-5445 | 1114060 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-G | closure-svc-lo-probe-G | check_G | 3.7 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3340009 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.2 | last meaningful line 1.5 h ago (436/1453 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 6.4 | last meaningful line 3.8 h ago (1549/2562 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-115132-29758 | 115132 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-8907 | s2eco-dp_kv3_pv_v3n | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-3745288 | s2eco-dp_kv3_pv_v3ne | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | so_52394_short_471ecf4ff4 | so_52394_short_471ecf4ff4 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 39.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 6.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-1895567 | s2eco-dp_ot_s81sl_leaf__t5 | - | 3.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-930366 | s2eco-dp_ot_s81sl_leaf__t61 | - | 3.6 |  | NO-DATA: no log found |  |
| intel2 | so_1097879_ff_8612 | so_1097879_ff_8612 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_1097879_tt_8612 | so_1097879_tt_8612 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3228402-32162 | 3228402 | parent_only_18 | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | codex-svclo-gpread3 | codex-svclo-gpread3 | - | 0.0 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 122.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-3337772 | s2eco-dp_col_h10_r0_p4__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-232414 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-273412 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-605179 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1243322_ff_88734 | so_1243322_ff_88734 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_1243322_tt_88734 | so_1243322_tt_88734 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-1233902-10358 | 1233902 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3529782-23518 | 3529782 | s2close.queue | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-2381973 | s2eco-dp_col_h10_r1__t1 | - | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-2469989 | s2eco-dp_col_h9_r0_p1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-4092029 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-2752208 | s2eco-dp_col_h9_r1__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-179686 | s2eco-dp_col_h9_r2__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 20.6 | last meaningful line 7.0 h ago (1407/2422 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 17.8 | last meaningful line 9.8 h ago (346/346 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 20.2 | drt_violations best 4 last 4 rows 40 | before-window best 127442, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 17.6 | last meaningful line 3.3 h ago (48/49 lines) | PROGRESS: log still growing |  |
| epyc8 | klegacy-ot_s81sl_xrt1_rf1-40440 | ot_s81sl_xrt1_rf1 | 5_1_grt | 1.0 | repair_TNS best 0 last 0 rows 159 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

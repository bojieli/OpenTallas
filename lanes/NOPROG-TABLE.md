# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-19 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 17, 'YOUNG': 44, 'KEEP': 88, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-303924 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 33.0 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-769876 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 34.9 | last meaningful line 20.2 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-740226 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 32.9 | last meaningful line 20.1 h ago (95/95 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-799940 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 34.9 | last meaningful line 20.2 h ago (83/83 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | dpkit-kv3_pv_v6-1758805 | kv3_pv_v6 | 5_2_route | 20.4 | drt_violations best 1796 last 2630 rows 25 | before-window best 1796, window best 2630 | NO-PROGRESS: drt_violations best 2630 vs 1796 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (KV-PV-REBUILD decides;  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_5_place_dp | 38.1 | last meaningful line 20.2 h ago (98/98 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 17.6 | last meaningful line 17.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 11.9 | last meaningful line 11.8 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| epyc9 | dpkit-kv3_pv_v5n-1101040 | kv3_pv_v5n | 5_2_route | 11.7 | drt_violations best 1225 last 1225 rows 8 | before-window best 124338, window best 1225 | R5 iteration 5 report: 1132 of | DRT-BOX-STALL: iteration 5 report: 1132 of 1436 markers inside one 100 um box at x550 y750 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 14.5 | grt rounds 12 overflow 6:47238 -> 7:42223 -> 8:40347 -> 9:33542 -> 10:30545 -> 11:29032 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | ap-render-dpkit-ot_s81sl_kv_leaf__t2-2559455-2759518 | ap-render-dpkit-ot_s81sl_kv_leaf__t2-2559455 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-kv3_hgi_v6-171814 | kv3_hgi_v6 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (360/361 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 3_1_place_gp_skip_io | 4.0 | overflow best 0.7398 last 0.7398 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2055369 | kv3_hub_Wi | 5_1_grt | 3.3 | last meaningful line 1.3 h ago (382/1405 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-2056238 | kv3_hub_Wi | 5_1_grt | 3.3 | last meaningful line 1.3 h ago (382/1407 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-455199 | kv3_pv_v1n | 3_5_place_dp | 3.9 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-1209018 | kv3_pv_v4ne | 5_2_route | 2.2 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t2-2559455 | ot_s81sl_kv_leaf__t2 | 4_1_cts | 3.2 | last meaningful line 0.4 h ago (62/62 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3306672-9051 | 3306672 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3900599-8163 | 3900599 | run | 1.3 | last meaningful line 1.1 h ago (5/5 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | ppr-dpkit-ot_s81sl_kv_leaf__t2-2559455-2716656 | ppr-dpkit-ot_s81sl_kv_leaf__t2-2559455 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-2345098 | s2eco-dp_ot_s81sl_leaf__t7 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-951350 | dsdv_slice_c1x_C__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-1120714 | dsdv_slice_iq_C__t1 | 5_1_grt | 0.7 | last meaningful line 0.3 h ago (359/1366 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-1569994 | kv3_pv_v3 | 5_1_grt | 4.0 | last meaningful line 1.5 h ago (409/1426 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v3-2112310 | kv3_pv_v3 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (364/1373 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-331778 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 1.4 | overflow best 0.8564 last 0.8564 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | otc-1784013-11347 | 1784013 | run | 3.8 | last meaningful line 3.8 h ago (3/3 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-869712-11127 | 869712 | run | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 17.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1567234-0-check | ot-rb-1567234-0-check | check | 1.0 | last meaningful line 0.1 h ago (15369/15369 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | ot-rb-1822683-0-check | ot-rb-1822683-0-check | check | 0.6 | last meaningful line 0.1 h ago (11310/11310 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | ot-rb-1944329-0-check | ot-rb-1944329-0-check | check | 0.4 | last meaningful line 0.1 h ago (21416/21416 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1286626-3862 | 1286626 | run | 1.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1288898-4136 | 1288898 | run | 1.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1294245-29267 | 1294245 | run | 1.5 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-1090451 | s2eco-dp_ot_s81sl_leaf__t44 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t65-3561181 | s2eco-dp_ot_s81sl_leaf__t65 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | qcs-clean3-2097132 | qcs-clean3 | route | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-178545 | kv3_pv_v4n | 5_2_route | 4.7 | last meaningful line 0.5 h ago (408/409 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-450438 | kv3_pv_v4n | 5_2_route | 4.5 | last meaningful line 0.2 h ago (214/214 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-789598 | s2eco-dp_ot_s81sl_leaf__t2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-3944875 | s2eco-dp_ot_s81sl_leaf__t24 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t34-3030672 | s2eco-dp_ot_s81sl_leaf__t34 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t3-2744262 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.7 | last meaningful line 0.2 h ago (15254/15254 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-1998950-20683 | 1998950 | stage2_queue.signoff-census | 1.9 | last meaningful line 1.8 h ago (10/10 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-2655533-16507 | 2655533 | stage2_queue.signoff-census | 1.8 | last meaningful line 1.8 h ago (8/8 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-3047543-14311 | 3047543 | stage2_queue.signoff-census | 5.4 | last meaningful line 5.3 h ago (7/7 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mu_LP__t2-1045253 | s2eco-dp_dsdv_slice_lepw_mu_LP__t2 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_gunit__t1-961424 | s2eco-dp_gunit__t1 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_hroot-3406171 | s2eco-dp_kv3_hroot | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2308192 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2656497_pg_54873 | so_2656497_pg_54873 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2318687 | dsdv_slice_c1x_C__t5 | 5_1_grt | 17.0 | last meaningful line 0.8 h ago (366/1373 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-2261840 | dsdv_slice_c1x_C__t7 | 5_1_grt | 17.0 | last meaningful line 2.5 h ago (385/1398 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-2207720 | dsdv_slice_c1x_C__t8 | 5_1_grt | 17.0 | last meaningful line 0.3 h ago (371/375 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2374900 | dsdv_slice_c3x_C__t1 | 5_1_grt | 17.0 | last meaningful line 0.1 h ago (350/366 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_iq_C__t1-4070157 | dsdv_slice_iq_C__t1 | 5_1_grt | 17.8 | last meaningful line 2.2 h ago (370/1381 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-3576192 | dsdv_slice_kv512_C__t1 | 5_1_grt | 16.5 | last meaningful line 0.8 h ago (373/377 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_mu_C__t1-4063940 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 16.4 | last meaningful line 0.5 h ago (368/372 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mu_C__t1-1259894 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 17.4 | last meaningful line 2.5 h ago (368/1387 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 12.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-3873622 | s2eco-dp_kv3_pc_v1 | stage2_queue.signoff-census | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-2190341 | s2eco-dp_ot_s81sl_leaf__t16 | stage2_queue.signoff-census | 1.9 | last meaningful line 1.8 h ago (12/12 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-2256802 | s2eco-dp_ot_s81sl_leaf__t17 | stage2_queue.signoff-census | 0.0 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2776596-12906 | 2776596 | run | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 95.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2078112-5277 | 2078112 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-24888-25819 | 24888 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-322127-21779 | 322127 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-408167-6821 | 408167 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4127075-15308 | 4127075 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-661095-2781 | 661095 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-714142-31282 | 714142 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-718822-13482 | 718822 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-76336-10041 | 76336 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-882248-2240 | 882248 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p3__t1__cl31d0dc4b-4061030 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-4076376 | s2eco-dp_col_h9_r0_p4__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvc93af856-2039896 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv6398a5b7-684935 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvbdbd69f2-544753 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pvde240d6d-858314 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2468511 | s2eco-dp_col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv15cef3f7-230976 | s2eco-dp_col_h9_r1__t1 | - | 10.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv47efee8f-2353414 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv06a1adf6-3984425 | s2eco-dp_col_h9_r2__t1 | - | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv467913cc-1879041 | s2eco-dp_col_h9_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv7a260fc0-55170 | s2eco-dp_col_h9_r2__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_303412_short_d1dadd477f | so_303412_short_d1dadd477f | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_670994_ff_39314 | so_670994_ff_39314 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_670994_tt_39314 | so_670994_tt_39314 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_795884_ff_73581 | so_795884_ff_73581 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_795884_tt_73581 | so_795884_tt_73581 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3854388 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 3.5 |  | KEEP: t4_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t4 live-plan bas |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3659458 | s2eco-dp_col_h10_r0_p1__t1 | - | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd8c0565f-2271259 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r2__t1__cl99efd374__pv1619ecc6-1907574 | s2eco-dp_col_h10_r2__t1 | s2close.queue | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-501747 | s2eco-dp_col_h9_r0_p3__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3616688 | s2eco-dp_col_h9_r0_p3__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv152ea348-1714517 | s2eco-dp_col_h9_r1__t1 | - | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv4108910d-3294670 | s2eco-dp_col_h9_r1__t1 | - | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv461b5256-1711925 | s2eco-dp_col_h9_r1__t1 | - | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49f0ba38-4106986 | s2eco-dp_col_h9_r1__t1 | - | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv58f6356d-1712531 | s2eco-dp_col_h9_r1__t1 | - | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1714872 | s2eco-dp_col_h9_r1__t1 | - | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv9a5bd576-1546728 | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvadb6c679-1715246 | s2eco-dp_col_h9_r1__t1 | - | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvc22584f3-1219238 | s2eco-dp_col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-1717607 | s2eco-dp_col_h9_r2__t1 | - | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv1aac64f0-1720960 | s2eco-dp_col_h9_r2__t1 | - | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pve171243a-1721651 | s2eco-dp_col_h9_r2__t1 | - | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-581680 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 3.5 |  | KEEP: t3_live_m11	S81-DSDV-PREFLOOR	COORD 12-19/20: dsdv_slice_c1x_C__t3 live-plan bas |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pv07945c1e-2128113 | s2eco-dp_col_h10_r0_p4__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p4__t1__pvc9270d09-1555519 | s2eco-dp_col_h10_r0_p4__t1 | - | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r1__t1__cld01bb4ae-2523330 | s2eco-dp_col_h10_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__cl8b686b3e-1353709 | s2eco-dp_col_h10_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r2__t1__clac068e56-1336612 | s2eco-dp_col_h10_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-1628363 | s2eco-dp_col_h9_r0_p3__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-1844489 | s2eco-dp_col_h9_r0_p3__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p5__t1__pvbca8d846-1617457 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-1353403 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f-922221 | s2eco-dp_col_h9_r1__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv534ef85e-1994974 | s2eco-dp_col_h9_r1__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv87d52780-554523 | s2eco-dp_col_h9_r1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvd9381c1d-1944836 | s2eco-dp_col_h9_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-1410946 | s2eco-dp_col_h10_r1__t1 | - | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-4174068 | s2eco-dp_col_h10_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-1848088 | s2eco-dp_col_h10_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-3815773 | s2eco-dp_col_h9_r0_p1__t1 | - | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3395908 | s2eco-dp_col_h9_r0_p2__t1 | - | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3949814 | s2eco-dp_col_h9_r0_p2__t1 | - | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-3409113 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-3331973 | s2eco-dp_col_h9_r1__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe-1836667 | s2eco-dp_col_h9_r1__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvebe696ff-1889018 | s2eco-dp_col_h9_r1__t1 | - | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-3410240 | s2eco-dp_col_h9_r1__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-623481 | s2eco-dp_col_h9_r2__t1 | - | 6.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv858fb2ba-3865471 | s2eco-dp_col_h9_r2__t1 | - | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pve3ab90e7-3864543 | s2eco-dp_col_h9_r2__t1 | - | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-1855458 | s2eco-dp_col_h9_r2__t1 | - | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv09b9967e-3817209 | s2eco-dp_col_h9_r2__t1 | - | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-183641 | s2eco-dp_col_h9_r2__t1 | - | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv6827937d-3408483 | s2eco-dp_col_h9_r2__t1 | - | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3258867-1109369 | s2eco-dp_col_h9_r2__t1 | - | 8.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvb3f647ea-1888122 | s2eco-dp_col_h9_r2__t1 | - | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3934720 | s2eco-dp_col_h9_r2__t1 | - | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-1578643 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 8.7 | last meaningful line 6.7 h ago (1402/2421 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8422a4b86-935835 | s2eco-dp_kv3_pc_v1 | stage2_queue.signoff-census | 6.8 | last meaningful line 6.8 h ago (10/10 lines) | PROGRESS: computing (10.2 cores), quiet 6.75 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v3e-3002386 | s2eco-dp_kv3_pv_v3e | s2close.queue | 7.9 | last meaningful line 7.8 h ago (12/12 lines) | PROGRESS: computing (7.08 cores), quiet 7.76 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-1234227 | s2eco-dp_kv3_pv_v3n | s2close.queue | 11.5 | last meaningful line 11.5 h ago (6/6 lines) | PROGRESS: computing (5.75 cores), quiet 11.5 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-1240516 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 11.5 | last meaningful line 11.3 h ago (6/6 lines) | PROGRESS: computing (7.15 cores), quiet 11.29 h < 12 h: silence is not a stall while the C |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-3981949 | dsdv_slice_c1x_C__t10 | 4_1_cts | 16.4 | last meaningful line 0.0 h ago (7330/7331 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-3832727 | s2eco-dp_ot_s81sl_leaf__t5 | stage2_queue.signoff-census | 8.9 | last meaningful line 8.8 h ago (7/7 lines) | PROGRESS: computing (9.27 cores), quiet 8.77 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

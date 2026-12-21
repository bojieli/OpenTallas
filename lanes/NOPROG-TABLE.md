# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'YOUNG': 27, 'NO-DATA': 24, 'KEEP': 25, 'PROGRESS': 15, 'END-EARLY': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 20.3 | drt_violations best 1270 last 13118 rows 26 | before-window best 1270, window best 2254 | R5 iteration 25 report: 13118  | DRT-BOX-STALL: iteration 25 report: 13118 of 13118 markers inside one 100 um box at x2300 y350  | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1286626-3862 | 1286626 | run | 31.0 | last meaningful line 23.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 31.0 | last meaningful line 23.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 31.0 | last meaningful line 23.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 23.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-3774574-28549 | 3774574 | full | 20.1 | last meaningful line 12.0 h ago (346/346 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (CODEX-HDCTL-1220 decide |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 46.8 | last meaningful line 45.0 h ago (3606/3606 lines) | NO-PROGRESS: no new non-iteration log line for 45.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 4_1_cts | 4.9 | last meaningful line 0.1 h ago (9584/9584 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_2_route | 33.5 | drt_violations best 147986 last 147986 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-3917794 | kv3_pv_v1n | 3_3_place_gp | 0.7 | overflow best 0.3178 last 0.3178 rows 33 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3563879 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 3.5 | last meaningful line 3.0 h ago (1513/2524 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 33.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-146368-0-check | ot-rb-146368-0-check | check | 0.5 | last meaningful line 0.0 h ago (7482/7482 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3637790-13888 | 3637790 | parent_only_0 | 6.0 | last meaningful line 0.3 h ago (2041/2041 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 17.1 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 3.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2070514-28230 | 2070514 | macros_only_9 | 1.1 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2592208-697 | 2592208 | landing | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 23.9 |  | NO-DATA: no log found |  |
| epyc13 | so_1217348_pg_93068 | so_1217348_pg_93068 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2209972_pg_40002 | so_2209972_pg_40002 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2698257_ff_30080 | so_2698257_ff_30080 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2698257_tt_30080 | so_2698257_tt_30080 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 4.5 | last meaningful line 0.0 h ago (1265/1265 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.9 | last meaningful line 0.5 h ago (1404/1408 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 47.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1252310-13830 | 1252310 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 1.5 | last meaningful line 0.7 h ago (142/142 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-865876 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 9.7 |  | NO-DATA: no log found |  |
| epyc7 | qc326-hold-eco522 | qc326-hold-eco522 | route | 2.3 | last meaningful line 0.1 h ago (603/603 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | so_3263790_pg_15586 | so_3263790_pg_15586 | pg_check | 1.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | codex-bk7-post-e8 | codex-bk7-post-e8 | 3_5_place_dp | 0.4 | last meaningful line 0.3 h ago (143/143 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-3898296 | bk_sel__t2 | 5_2_route | 3.4 | drt_violations best 81568 last 81568 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-2243693 | hd_tile | 5_2_route | 0.7 | drt_violations best 17184 last 17184 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | ot-rb-3989594-2-final.drc | ot-rb-3989594-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-674176-2-final.drc | ot-rb-674176-2-final.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1504651-18266 | 1504651 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-601875-26623 | 601875 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc9 | codex-svclo-se7 | codex-svclo-se7 | 3_5_place_dp | 2.0 | last meaningful line 0.8 h ago (88/88 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-1895192-4025 | 1895192 | run | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3n-8907 | s2eco-dp_kv3_pv_v3n | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | so_1185490_pg_20164 | so_1185490_pg_20164 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1942440_short_66b362222b | so_1942440_short_66b362222b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 41.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 9.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 4.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2213529 | s2eco-dp_ot_s81sl_leaf__t5 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_1097879_pg_8612 | so_1097879_pg_8612 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | so_1866968_ff_36477 | so_1866968_ff_36477 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | so_1866968_tt_36477 | so_1866968_tt_36477 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2043987-12747 | 2043987 | merged_3 | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 124.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-758739 | s2eco-dp_col_h10_r0_p4__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-1189281 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-848648 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8d617470-536875 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3528254 | s2eco-dp_col_h10_r1__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-2469989 | s2eco-dp_col_h9_r0_p1__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 14.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1232951 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-4092029 | s2eco-dp_col_h9_r0_p6__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-179686 | s2eco-dp_col_h9_r2__t1 | - | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2577765_ff_4918 | so_2577765_ff_4918 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2577765_tt_4918 | so_2577765_tt_4918 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 18.9 | last meaningful line 5.8 h ago (361/1378 lines) | PROGRESS: log still growing |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 20.2 | last meaningful line 6.5 h ago (1513/2524 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2547605 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 6.8 | last meaningful line 5.8 h ago (361/1378 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 22.9 | last meaningful line 9.2 h ago (1407/2424 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 19.9 | last meaningful line 5.5 h ago (48/49 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 8.6 | last meaningful line 6.0 h ago (1549/2566 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 22.2 | drt_violations best 4 last 4 rows 52 | before-window best 127442, window best 4 | END-EARLY: flat low plateau at 4 violations: would end early (report mode) |  |

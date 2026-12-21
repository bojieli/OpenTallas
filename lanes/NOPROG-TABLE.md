# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 11:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 24, 'NO-DATA': 13, 'KEEP': 17, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 26.6 | drt_violations best 1270 last 4222 rows 30 | before-window best 1270, window best 4222 | NO-PROGRESS: drt_violations best 4222 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc14 | otc-1286626-3862 | 1286626 | run | 37.2 | last meaningful line 25.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 37.2 | last meaningful line 25.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 37.2 | last meaningful line 25.7 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 25.7 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 53.3 | last meaningful line 51.5 h ago (3606/3606 lines) | NO-PROGRESS: no new non-iteration log line for 51.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | generate_abstract | 39.8 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-3917794 | kv3_pv_v1n | 4_1_cts | 7.0 | last meaningful line 0.5 h ago (116/116 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-1710302 | kv3_pv_v4n | 5_2_route | 2.7 | last meaningful line 0.1 h ago (395/396 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 39.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | macros_only_0 | 12.3 | last meaningful line 0.8 h ago (646/646 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | so_609282_short_7cb4e4e38c | so_609282_short_7cb4e4e38c | generate_abstract | 0.6 | last meaningful line 0.3 h ago (99/99 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-1810768 | kv3_hgi_v7 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (364/365 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 9.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1567587-7498 | 1567587 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | otc-2182209-1029 | 2182209 | deck_pin | 0.6 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2203840-25789 | 2203840 | macros_only_10 | 0.6 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2218678-29689 | 2218678 | macros_only_20 | 0.6 | last meaningful line -0.0 h ago (1739/1739 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2237427-32464 | 2237427 | macros_only_17 | 0.6 | last meaningful line -0.0 h ago (1343/1343 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 30.2 |  | NO-DATA: no log found |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 53.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-1048358-8918 | 1048358 | route | 0.4 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1260082-30783 | 1260082 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | s81columns1221_armV_grt | s81columns1221_armV_grt | otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3240510-18695 | 3240510 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-3570087-8229 | 3570087 | route | 0.1 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | s81columns1221_armW_grt | s81columns1221_armW_grt | otrun | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-2854409 | bk_sel__t2 | 6_report | 4.8 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-1478129 | dsdv_slice_c1x_C__t6 | 5_2_route | 3.8 | drt_violations best 228276 last 228276 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1519183 | dsdv_slice_lepe_nh_mus_C__t1 | 5_2_route | 3.8 | drt_violations best 224892 last 224892 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-2738178-29349 | 2738178 | route | 2.2 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-34412-25380 | 34412 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-2030592 | s2eco-dp_kv3_pc_v1 | - | 4.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-1615044 | s2eco-dp_ot_s81sl_leaf__t61 | - | 4.4 |  | NO-DATA: no log found |  |
| intel2 | so_2722116_ff_52170 | so_2722116_ff_52170 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_2722116_tt_52170 | so_2722116_tt_52170 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 131.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3528254 | s2eco-dp_col_h10_r1__t1 | - | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-241934 | s2eco-dp_col_h10_r1__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-2469989 | s2eco-dp_col_h9_r0_p1__t1 | - | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-933520 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-1316782 | s2eco-dp_col_h9_r0_p6__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-6157 | s2eco-dp_col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-269047 | s2eco-dp_col_h9_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-3690759 | s2eco-dp_col_h9_r2__t1 | - | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 25.2 | last meaningful line 10.4 h ago (361/1382 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 26.5 | last meaningful line 5.5 h ago (1513/2534 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 10.7 | last meaningful line 0.0 h ago (895/895 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 12.2 | last meaningful line 6.7 h ago (1404/2423 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 26.3 | last meaningful line 4.5 h ago (658/658 lines) | PROGRESS: log still growing |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 8.0 | last meaningful line 0.2 h ago (170/170 lines) | PROGRESS: log still growing |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 26.1 | last meaningful line 5.3 h ago (52/53 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

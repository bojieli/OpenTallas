# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'YOUNG': 24, 'NO-DATA': 22, 'KEEP': 23, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 22.6 | drt_violations best 1270 last 5908 rows 27 | before-window best 1270, window best 2254 | R5 iteration 25 report: 13118 o | DRT-BOX-STALL: iteration 25 report: 13118 of 13118 markers inside one 100 um box at x2300 y350  | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-1286626-3862 | 1286626 | run | 33.2 | last meaningful line 24.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 24.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 33.2 | last meaningful line 24.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 24.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 33.2 | last meaningful line 24.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 24.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 49.3 | last meaningful line 28.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | launch | 22.1 | last meaningful line 19.4 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 19.4 h | REPORT-ONLY: lane-own kit (CODEX-SVCLO-1220 decide |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 5_1_grt | 7.1 | last meaningful line 1.3 h ago (366/1381 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 6_report | 35.8 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-3917794 | kv3_pv_v1n | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3563879 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 5.8 | last meaningful line 5.2 h ago (1513/2528 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 35.7 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 5.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1548194-6610 | 1548194 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 26.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-752703-2365 | 752703 | merged_1 | 1.0 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-818278-12889 | 818278 | macros_only_2 | 1.0 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hgi_v7-4138660 | s2eco-dp_kv3_hgi_v7 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-10976 | s2eco-dp_ot_s81sl_leaf__t8 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 6.7 | last meaningful line 0.3 h ago (336/336 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.2 | last meaningful line 2.7 h ago (1404/2415 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 49.6 |  | NO-DATA: no log found |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (148/148 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 6_report | 24.7 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-374083 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_5_place_dp | 0.7 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5-865876 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (1334/2347 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | ot-canary-1353353 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1205425-31770 | 1205425 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1297177-23700 | 1297177 | sta | 0.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2632264 | s2eco-dp_kv3_pc_v1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 12.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-bk_sel__t2-2854409 | bk_sel__t2 | 5_2_route | 0.8 | last meaningful line 0.2 h ago (1384/1385 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-bk_sel__t2-3898296 | bk_sel__t2 | generate_abstract | 5.6 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3417651-9193 | 3417651 | otrun4 | 0.4 | last meaningful line 0.0 h ago (24742/24742 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3947224-26623 | 3947224 | stage1 | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3951639-8350 | 3951639 | slew.TT | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 11.1 |  | NO-DATA: no log found |  |
| epyc8 | so_3931635_short_7955717da6 | so_3931635_short_7955717da6 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | codex-svclo-se7 | codex-svclo-se7 | 3_5_place_dp | 4.2 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-2396994 | s2eco-dp_kv3_pv_v3ne | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | so_3547418_short_d3e6c9f888 | so_3547418_short_d3e6c9f888 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-1124782-31664 | 1124782 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-3302101-5966 | 3302101 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-2030592 | s2eco-dp_kv3_pc_v1 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 6.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-2213529 | s2eco-dp_ot_s81sl_leaf__t5 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-1615044 | s2eco-dp_ot_s81sl_leaf__t61 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-747266-22848 | 747266 | landing | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-778373-27650 | 778373 | def | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 127.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-150773 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pv0713a75a-3528254 | s2eco-dp_col_h10_r1__t1 | - | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-241934 | s2eco-dp_col_h10_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvb49c16c8-2469989 | s2eco-dp_col_h9_r0_p1__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-1232951 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-4092029 | s2eco-dp_col_h9_r0_p6__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__cl774acf45__pv11b6518d-179686 | s2eco-dp_col_h9_r2__t1 | - | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-2560705 | s2eco-dp_col_h9_r2__t1 | - | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 14.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 7.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2927244_ff_217 | so_2927244_ff_217 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2927244_tt_217 | so_2927244_tt_217 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 21.2 | last meaningful line 6.4 h ago (361/1382 lines) | PROGRESS: log still growing |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 22.5 | last meaningful line 8.7 h ago (1513/2528 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | otc-3637790-13888 | 3637790 | run2 | 8.3 | last meaningful line 7.7 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 7.66 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 25.1 | last meaningful line 11.5 h ago (1407/2426 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 22.3 | last meaningful line 0.5 h ago (658/658 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 10.9 | last meaningful line 8.3 h ago (1549/2568 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

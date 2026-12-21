# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 25, 'NO-DATA': 27, 'KEEP': 23, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 16.6 | drt_violations best 1270 last 2362 rows 23 | before-window best 1270, window best 2362 | NO-PROGRESS: drt_violations best 2362 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc14 | otc-1286626-3862 | 1286626 | run | 27.2 | last meaningful line 22.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1288898-4136 | 1288898 | run | 27.2 | last meaningful line 22.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc14 | otc-1294245-29267 | 1294245 | run | 27.2 | last meaningful line 22.4 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 22.4 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 43.3 | last meaningful line 28.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 28.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc8 | closurekv-hold-v3reband-m9 | closurekv-hold-v3reband-m9 | marker_keeper | 37.7 | last meaningful line 25.9 h ago (3/3 lines) | NO-PROGRESS: no new non-iteration log line for 25.9 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (CLOSURE-KV decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-4180219 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 40.2 | grt rounds 19 overflow 13:29561 -> 14:29237 -> 15:28484 -> 16:28409 -> 17:27423 -> 18:26980 | GRT-LABEL: DESIGN-FAIL: overflow 30545 at round 10 > 1000 |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 15.2 | last meaningful line 2.0 h ago (361/1370 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 16.5 | last meaningful line 2.7 h ago (1513/2522 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-1242613 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_C-38774 | kv3_hub_C | 5_2_route | 29.8 | last meaningful line 0.2 h ago (460/461 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2547605 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 3.0 | last meaningful line 2.0 h ago (361/1370 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-1697097 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 3.7 | last meaningful line 2.7 h ago (1513/2522 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 29.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | run2 | 2.3 | last meaningful line 1.7 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-277032 | s2eco-dp_kv3_pv_v4n | - | 13.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t7-3872487 | s2eco-dp_ot_s81sl_leaf__t7 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc10 | so_606085_ff_97829 | so_606085_ff_97829 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_606085_tt_97829 | so_606085_tt_97829 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2857243 | kv3_hgi_v1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v7-4016391 | kv3_hgi_v7 | 5_2_route | 2.5 | drt_violations best 110209 last 110209 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-3610852 | ot_s81sl_leaf__t8 | 5_2_route | 2.9 | drt_violations best 109835 last 109835 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-2743970-11132 | 2743970 | stage1_r1221pg | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 20.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t6-1383481 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-2224672 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.0 h ago (812/812 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t72-2622072 | ot_s81sl_leaf__t72 | 3_2_place_iop | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-997622 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 2.2 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 43.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2482507-13217 | 2482507 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-2762848-32541 | 2762848 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-1964584 | s2eco-dp_kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-2090934 | s2eco-dp_kv3_pc_v1 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t2-2401140 | s2eco-dp_ot_s81sl_leaf__t2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-bk_sel__t2-3212580 | bk_sel__t2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_tile-3359246 | hd_tile | 5_1_grt | 0.1 | grt_overflow best 2 last 4 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1-1846864 | s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t26-576209 | s2eco-dp_ot_s81sl_leaf__t26 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-G | closure-svc-lo-probe-G | check_G | 2.2 | last meaningful line 0.6 h ago (5/5 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-3853360 | dsdv_slice_c1x_C__t6 | 5_1_grt | 2.1 | last meaningful line 0.7 h ago (355/1366 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3868971 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 2.1 | last meaningful line 0.5 h ago (357/1368 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3340009 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.7 | last meaningful line 0.1 h ago (419/435 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6-1916690 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 4.9 | last meaningful line 2.3 h ago (1549/2558 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-cbx_q10__cl94a12200_h-2953510 | s2eco-cbx_q10 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v3ne-3745288 | s2eco-dp_kv3_pv_v3ne | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3023720_ff_41667 | so_3023720_ff_41667 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3023720_tt_41667 | so_3023720_tt_41667 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-2044485 | s2eco-dp_hd_lep0N | - | 37.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r884969661-1801809 | s2eco-dp_kv3_pc_v1 | - | 13.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t16-3001133 | s2eco-dp_ot_s81sl_leaf__t16 | - | 5.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t17-3999693 | s2eco-dp_ot_s81sl_leaf__t17 | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t5-1895567 | s2eco-dp_ot_s81sl_leaf__t5 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-930366 | s2eco-dp_ot_s81sl_leaf__t61 | - | 2.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 121.3 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pv5b623e07-3337772 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p4__t1__pvd11cc58b-232414 | s2eco-dp_col_h10_r0_p4__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvf71da13a-273412 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p6__t1__pv7808008f-3650171 | s2eco-dp_col_h9_r0_p6__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_69617_short_4120a7b532 | so_69617_short_4120a7b532 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-187373 | s2eco-dp_col_h10_r0_p1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1-3809375 | s2eco-dp_col_h10_r1__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h10_r1__t1__cl95b37463__pvce76611c-2381973 | s2eco-dp_col_h10_r1__t1 | - | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3775624 | s2eco-dp_col_h9_r0_p2__t1 | - | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p6__t1__pv8241ebb8-1572920 | s2eco-dp_col_h9_r0_p6__t1 | - | 10.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pvac06e607-1800476 | s2eco-dp_col_h9_r1__t1 | - | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pvee46d7b8-4149740 | s2eco-dp_col_h9_r1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pv31e47bd5-2684352 | s2eco-dp_col_h9_r2__t1 | - | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvdc7d4221-1085174 | s2eco-dp_col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_1575151_short_c7feb53f7f | so_1575151_short_c7feb53f7f | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_873328_short_f6ff827570 | so_873328_short_f6ff827570 | scan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-793421 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 19.1 | last meaningful line 5.5 h ago (1407/2420 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3774574-28549 | 3774574 | full | 16.3 | last meaningful line 8.3 h ago (346/346 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-kv3_pv_v4n-4139823 | kv3_pv_v4n | 5_2_route | 18.7 | drt_violations best 502 last 502 rows 5 | before-window best 127442, window best 502 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 16.1 | last meaningful line 4.8 h ago (46/47 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

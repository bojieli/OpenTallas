# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 22:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 2, 'YOUNG': 47, 'NO-DATA': 18, 'KEEP': 16, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 27.6 | last meaningful line 21.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_hub_Wi-1596111 | kv3_hub_Wi | 5_1_grt | 4.1 | grt rounds 2 overflow 5:9888 -> 10:1415 | GRT-LABEL: DESIGN-FAIL: overflow 1415 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 17.8 | grt rounds 2 overflow 5:62363 -> 10:54938 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | 5_2_route | 4.6 | drt_violations best 750 last 750 rows 4 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3475660 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 1.7 | last meaningful line 1.3 h ago (350/1359 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | so_1143393_pg_11909 | so_1143393_pg_11909 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 4_1_cts | 3.2 | last meaningful line 0.5 h ago (6868/6868 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 4_1_cts | 3.2 | last meaningful line 0.5 h ago (6819/6819 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-3891892 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.6 | overflow best 0.2989 last 0.4585 rows 88 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-2401925 | dsdv_slice_c1x_C__t9 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (1410/2419 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c3x_C__t1-1784850 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1073944 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 0.8 | last meaningful line 0.2 h ago (133/133 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2536542 | kv3_pc_v1 | 2_1_floorplan | 0.1 | repair_Viol best 8509 last 8509 rows 1163 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-278386 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.2 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t4_att-326110 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-315958 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.1 | last meaningful line 0.2 h ago (95/95 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1974664-5718 | 1974664 | run | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2747612-8917 | 2747612 | sinks_counted | 0.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2754651-1278 | 2754651 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2755739-14438 | 2755739 | sinks_counted | 0.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3582422-25117 | 3582422 | shorts | 1.8 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-kv3_hg_v3-256806 | kv3_hg_v3 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 5.2 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 3.5 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3934353 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.1 | last meaningful line 0.8 h ago (371/1377 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4090192 | dsdv_slice_lepw_mus_C__t1 | 2_1_floorplan | 0.9 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 18.6 | last meaningful line 0.8 h ago (180/180 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-326994 | kv3_pv_v1e | 5_1_grt | 2.8 | last meaningful line 0.7 h ago (359/1378 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 5_1_grt | 10.8 | last meaningful line 1.5 h ago (303/1312 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-1914195 | kv3_pv_v3 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (377/378 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 2.2 | last meaningful line 1.5 h ago (98/98 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1126760-17329 | 1126760 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1412218-4314 | 1412218 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1419250-32624 | 1419250 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 14.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 14.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3036676-19396 | 3036676 | stats_before | 4.8 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-4102115-1157 | 4102115 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-636567-20436 | 636567 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_hd_lep0N_w-2748130 | s2eco-dp_hd_lep0N_w | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5n-3828792 | s2eco-dp_kv3_pv_v5n | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_ff_87724 | so_2488263_ff_87724 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2488263_tt_87724 | so_2488263_tt_87724 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | so_2519986_ff_87369 | so_2519986_ff_87369 | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | so_2519986_tt_87369 | so_2519986_tt_87369 | s2close.queue | 1.7 | last meaningful line 1.6 h ago (2/2 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t6-3697785 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.1 | overflow best 0.6533 last 0.6533 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otc-2482964-4840 | 2482964 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-683340 | ot_s81sl_leaf__t6 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1124732-28149 | 1124732 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (2332/2332 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-863228 | s2eco-dp_kv3_pc | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-4026944 | s2eco-dp_ot_s81sl_leaf__t12 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1492995_ff_10134 | so_1492995_ff_10134 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_1492995_tt_10134 | so_1492995_tt_10134 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (123/123 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_2409342_ff_93610 | so_2409342_ff_93610 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (92/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_2409342_tt_93610 | so_2409342_tt_93610 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (92/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_2409602_ff_47396 | so_2409602_ff_47396 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (92/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_2409602_tt_47396 | so_2409602_tt_47396 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (92/92 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_305251_ff_16094 | so_305251_ff_16094 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_305251_tt_16094 | so_305251_tt_16094 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.3 h ago (149/149 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1989073 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2066272 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-1938407 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1943254 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3601497-13751 | 3601497 | shorts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3608635-23509 | 3608635 | shorts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 20.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2507569 | dsdv_slice_c1x_C__t6 | selrange | 1.7 |  | KEEP: S81-DSDV-PREFLOOR/c1x_t6.m11b	S81-DSDV-PREFLOOR	KEEP 12-17: c1x_t6 M11 LAYER ARM |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 23.1 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 22.9 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 26.4 | last meaningful line 1.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 27.8 | last meaningful line 0.1 h ago (2813/2813 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

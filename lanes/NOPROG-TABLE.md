# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-16 20:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 45, 'NO-DATA': 19, 'KEEP': 16, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 25.3 | last meaningful line 21.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-157973 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 20.4 | overflow best 0.2951 last 0.4977 rows 2123 | before-window best 0.2951, window best 0.3733 | NO-PROGRESS: overflow best 0.3733 vs 0.2951 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-NOMOVER decides; ne |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t3-1895025 | dsdv_slice_c1x_C__t3 | 5_1_grt | 15.8 | grt rounds 3 overflow 5:108557 -> 10:90834 -> 15:80224 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 15.6 | grt rounds 1 overflow 5:62363 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-glue-2331628 | glue | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | abstract_exact | 24.1 | last meaningful line 3.4 h ago (7/7 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5-3494297 | kv3_pv_v5 | 5_2_route | 2.3 | last meaningful line 0.1 h ago (403/404 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-2541985 | sle_ctl | 2_1_floorplan | 0.1 | repair_Viol best 2599 last 2599 rows 254 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-slw_su_c__cl19bb38ef-3340678 | slw_su_c | 6_report | 14.7 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1143393_ff_11909 | so_1143393_ff_11909 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1143393_tt_11909 | so_1143393_tt_11909 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1947491 | dsdv_slice_c1x_C__t1 | 3_1_place_gp_skip_io | 0.9 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-1973988 | dsdv_slice_c1x_C__t1 | 2_3_floorplan_tapcell | 0.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2627243 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2641511 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-2401925 | dsdv_slice_c1x_C__t9 | 1_synth | 0.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-1930200 | ot_s81sl_leaf__t7 | 5_1_grt | 0.9 | last meaningful line 0.5 h ago (320/1339 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 3.0 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3365181 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.5 h ago (133/133 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3934353 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 0.9 | last meaningful line 0.3 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-1905467 | kv3_hub_C | 3_5_place_dp | 16.3 | last meaningful line 2.5 h ago (97/97 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1596111 | kv3_hub_Wi | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (12161/12161 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1e-326994 | kv3_pv_v1e | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (77/77 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3178902 | kv3_pv_v1n | 5_1_grt | 8.6 | last meaningful line 0.1 h ago (185/185 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2088799 | kv3_pv_v3 | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4-641698 | kv3_pv_v4 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (84/84 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1074476 | kv3_pv_v4n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3630559 | kv3_pv_v6 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6-3919715 | kv3_pv_v6 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (231/231 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2076061 | kv3_pv_v6n | abstract_exact | 11.7 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1276411 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9974 last 0.9974 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | otc-1386792-6025 | 1386792 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1419177-13067 | 1419177 | abstract_exact | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1822279-15586 | 1822279 | - | 11.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-1822283-14326 | 1822283 | - | 11.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-2684294-2771 | 2684294 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3036676-19396 | 3036676 | stats_before | 2.6 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5n-3828792 | s2eco-dp_kv3_pv_v5n | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-2602123 | s2eco-dp_kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1286188 | s2eco-dp_kv3_pv_v6ne | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | so_503204_ff_74950 | so_503204_ff_74950 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_503204_tt_74950 | so_503204_tt_74950 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3238604-0-digest | ot-rb-3238604-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2799203-20351 | 2799203 | s2close_resume1 | 0.9 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3617380-7776 | 3617380 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3113/3113 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4027119-24802 | 4027119 | s2close.queue | 0.4 | last meaningful line 0.2 h ago (2308/2308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-868357-23326 | 868357 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-930864-15950 | 930864 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2331/2331 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-930865-232 | 930865 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (2331/2331 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pv_v6e-2651488 | s2eco-dp_kv3_pv_v6e | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-1890508 | s2eco-dp_ot_s81sl_leaf__t12 | s2close.queue | 1.1 | last meaningful line 0.5 h ago (3113/3113 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1670202 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_stm_v1__cle34a73c3-1550840 | s2eco-dp_slw_stm_v1 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_ff_72359 | so_2609116_ff_72359 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2609116_tt_72359 | so_2609116_tt_72359 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3238198_ff_82273 | so_3238198_ff_82273 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (89/89 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_3238198_tt_82273 | so_3238198_tt_82273 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (89/89 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_343460_ff_18658 | so_343460_ff_18658 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_343460_tt_18658 | so_343460_tt_18658 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3893998_ff_57038 | so_3893998_ff_57038 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3893998_tt_57038 | so_3893998_tt_57038 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3894402_ff_40459 | so_3894402_ff_40459 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | so_3894402_tt_40459 | so_3894402_tt_40459 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2451558-21188 | 2451558 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2453242-19076 | 2453242 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2453654-9531 | 2453654 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2456856-28311 | 2456856 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3496990 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 18.3 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc13 | otc-1469628-7019 | 1469628 | shorts | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t5-3174372 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 18.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 20.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 20.7 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 22.1 |  | KEEP: S81-SVC-HPWL-ARMS/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo arms A-G + DPL-ha |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 25.5 | last meaningful line 0.2 h ago (2573/2573 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

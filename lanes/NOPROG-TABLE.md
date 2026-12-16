# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 21:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 63, 'NO-DATA': 22, 'KEEP': 25, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 26.7 | overflow best 0.217 last 0.4028 rows 5083 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 26.8 | overflow best 0.2268 last 0.4451 rows 3801 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 43.8 | last meaningful line 21.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 14.4 | last meaningful line 14.3 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (427/427 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (49/49 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (83/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 3_3_place_gp | 1.4 | overflow best 0.6116 last 0.6116 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-3410120 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2964453 | kv3_pv_v2ne | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 4_1_cts | 2.0 | last meaningful line 0.3 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2886297 | kv3_pv_v4ne | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 1.6 | last meaningful line 0.2 h ago (307/308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 5_2_route | 1.8 | drt_violations best 26080 last 26080 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 1.7 | last meaningful line 0.2 h ago (312/313 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3852221-11167 | 3852221 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 2.0 | last meaningful line 0.2 h ago (115/116 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3800554_short_a602936728 | so_3800554_short_a602936728 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (7115/7115 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 2.0 | last meaningful line 0.2 h ago (406/407 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.9 | overflow best 0.6417 last 0.6417 rows 28 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.1 | last meaningful line 0.0 h ago (1179/1179 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239 | ot_s81sl_xrt1_rfjtall | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (848/898 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239-lec | ot_s81sl_xrt1_rfjtall | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (848/898 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-1560256-24660 | 1560256 | drt | 1.8 | last meaningful line 0.0 h ago (913/913 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1583937-275 | 1583937 | drt | 1.8 | last meaningful line 0.0 h ago (985/985 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1595075-13140 | 1595075 | drt | 1.8 | last meaningful line 0.1 h ago (958/958 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1615166-10308 | 1615166 | drt | 1.8 | last meaningful line 0.1 h ago (821/821 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-1638310-26834 | 1638310 | drt | 1.7 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | otc-1741433-14535 | 1741433 | drt | 1.6 | last meaningful line 0.2 h ago (1012/1012 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1816487-11025 | 1816487 | drt | 1.6 | last meaningful line 0.2 h ago (699/699 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-1913269-25695 | 1913269 | drt | 1.5 | last meaningful line 0.3 h ago (1011/1011 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-2562593 | s2eco-dp_hd_lep0N_w | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | s81bksel_pinfix | s81bksel_pinfix | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 1.8 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2594864-24082 | 2594864 | steps | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2660008-26134 | 2660008 | crop | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2283086 | kv3_pv_v1e | 5_1_grt | 0.9 | last meaningful line 0.3 h ago (275/1280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-165072 | kv3_pv_v3e | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.9 | last meaningful line 0.0 h ago (873/873 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (311/312 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9356 last 0.9356 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2357425 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (6/6 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_serdes__t1__clfe1f0815-897200 | s2eco-dp_serdes__t1 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_398747_short_6aea2957b9 | so_398747_short_6aea2957b9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_4059436_short_22e9dde133 | so_4059436_short_22e9dde133 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_469713_short_00ea682af4 | so_469713_short_00ea682af4 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.0 | last meaningful line 0.2 h ago (232/232 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-2146075 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (284/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (286/287 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 3.0 | drt_violations best 66958 last 66958 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 3_5_place_dp | 2.2 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 1.8 | last meaningful line 0.2 h ago (307/308 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 1.0 | repair_Viol best 4036 last 4036 rows 973 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | ot-rb-4103492-0-digest | ot-rb-4103492-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1780812 | s2wide_1780812 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781044 | s2wide_1781044 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2457572 | s2wide_2457572 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1781961_short_bca22e50a9 | so_1781961_short_bca22e50a9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2036491_pg_75785 | so_2036491_pg_75785 | s2close.queue | 1.4 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | so_370726_ff_38377 | so_370726_ff_38377 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1683/1683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_370726_tt_38377 | so_370726_tt_38377 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1683/1683 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-149897-2544 | 149897 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-52525-15223 | 52525 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-55018-10538 | 55018 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-57858-3783 | 57858 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 1.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 3.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3785504-21311 | 3785504 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2636747-7899 | 2636747 | landing | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | macros_only_22 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | macros_only_22 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | macros_only_21 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | macros_only_22 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | landing | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | macros_only_21 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | macros_only_3 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | macros_only_22 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | macros_only_26 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | macros_only_22 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | macros_only_21 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | macros_only_20 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | macros_only_21 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | macros_only_17 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | macros_only_21 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | macros_only_17 | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | deck_pin | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 17.7 | last meaningful line 9.2 h ago (1306/2323 lines) | PROGRESS: computing (1.07 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 6, 'YOUNG': 39, 'NO-DATA': 40, 'KEEP': 60, 'PROGRESS': 3, 'PAUSED': 71}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 15.5 | overflow best 0.2268 last 0.463 rows 1469 | before-window best 0.2268, window best 0.3811 | NO-PROGRESS: overflow best 0.3811 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 28.2 | last meaningful line 28.0 h ago (8/8 lines) | NO-PROGRESS: no new non-iteration log line for 28.0 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-759825 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 2.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1__r8dffc461a-1292515 | kv3_hg_v1__r8dffc461a | 5_1_grt | 1.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_1_grt | 1.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_1_grt | 1.5 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_1_grt | 1.2 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_1_grt | 1.7 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | codex_seam1212_full3_merge | codex_seam1212_full3_merge | route | 1.5 | last meaningful line 1.3 h ago (73/74 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-3061942 | hd_lep0N | 5_2_route | 5.3 | drt_violations best 99 last 114 rows 19 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2622874 | kv3_pc_v1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (283/284 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t22-748779 | ot_s81sl_leaf__t22 | 3_3_place_gp | 0.7 | overflow best 0.2923 last 0.2923 rows 35 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t46-690261 | ot_s81sl_leaf__t46 | 3_3_place_gp | 0.7 | overflow best 0.5339 last 0.5339 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-337501 | ot_s81sl_leaf__t52 | s2close.queue | 11.1 | last meaningful line 0.9 h ago (5/5 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-1495016-20206 | 1495016 | landing | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (11/11 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-441464 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-1346980 | s2eco-dp_kv3_pc_v1 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t2-203900 | s2eco-dp_ot_s81sl_leaf__t2 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-3504510 | s2eco-dp_ot_s81sl_leaf__t26 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1155712 | s2eco-dp_ot_s81sl_leaf__t28 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-3955922 | s2eco-dp_ot_s81sl_leaf__t47 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-3296375 | s2eco-dp_ot_s81sl_leaf__t54 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-858993 | s2eco-dp_ot_s81sl_leaf__t62 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3589010 | s2eco-dp_ot_s81sl_leaf__t71 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | acl-3959822 | acl | s2close.queue | 2.5 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_serdes-2310484 | hd_serdes | abstract_exact | 4.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 5_3_fillcell | 20.8 | last meaningful line 0.2 h ago (36/36 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1902175 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.6 | overflow best 0.2986 last 0.5618 rows 900 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | focused_mcnulty | focused_mcnulty | pg | 1.4 | last meaningful line 1.2 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-2413990-17829 | 2413990 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-3000972-17608 | 3000972 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3034122-3858 | 3034122 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3081039-4706 | 3081039 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-111057 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | so_3030883_short_57588cc052 | so_3030883_short_57588cc052 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_4079495_pg_93810 | so_4079495_pg_93810 | pg_check | 1.2 | last meaningful line 0.5 h ago (36/36 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 39.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-3387801 | slw_su_c | 6_report | 3.9 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-125574-2830 | 125574 | drt | 3.0 | last meaningful line 2.8 h ago (337/337 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-2428764-12 | 2428764 | merged_2 | 0.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t58-1905860 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | so_2907674_ff_85337 | so_2907674_ff_85337 | sta | 0.1 | last meaningful line 0.0 h ago (1655/1655 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2907674_tt_85337 | so_2907674_tt_85337 | sta | 0.1 | last meaningful line 0.0 h ago (2302/2302 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-4005283 | cbf_q00_s2 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | abstract_exact | 27.7 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-3706423 | ot_s81sl_leaf__t33 | generate_abstract | 6.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t36-1656131 | ot_s81sl_leaf__t36 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (110/110 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t61-3707596 | ot_s81sl_leaf__t61 | abstract_exact | 6.0 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-655886 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 7.9 | last meaningful line 3.0 h ago (2398/3407 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | ot-rb-4184412-0-digest | ot-rb-4184412-0-digest | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1158383-20436 | 1158383 | merge | 5.4 | last meaningful line 5.3 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | otc-2109315-24429 | 2109315 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2163930-2656 | 2163930 | abstract_exact | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-640738 | s2eco-dp_kv3_pc_v1 | signoff_launch | 3.5 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-385676 | s2eco-dp_kv3_pc_v1 | signoff_launch | 3.4 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8b2213035-1030791 | s2eco-dp_kv3_pc_v1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2117778_short_881ed7cbcc | so_2117778_short_881ed7cbcc | generate_abstract | 0.2 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1850465-21559 | 1850465 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1898423-10145 | 1898423 | qwen_compute.t.slw_su_c__cl19bb38ef | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3297878-4867 | 3297878 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (8/8 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbn_q01__clab6e67f2-4118417 | s2eco-dp_cbn_q01 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-4053262 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-2646687 | s2eco-dp_ot_s81sl_leaf__t51 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t9-54599 | s2eco-dp_ot_s81sl_leaf__t9 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_3095066_pg_88522 | so_3095066_pg_88522 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | so_732004_ff_62011 | so_732004_ff_62011 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_732004_tt_62011 | so_732004_tt_62011 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-2902614 | ot_s81sl_leaf__t67 | 5_1_grt | 1.4 | last meaningful line 0.3 h ago (325/1336 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-256615-25902 | 256615 | run | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3055999-25116 | 3055999 | - | 9.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3681764-1887 | 3681764 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-388883-32099 | 388883 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1-3729466 | s2eco-dp_dsdv_slice_lepe_nh_mus_LP__t1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-612296 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-2384300 | s2eco-dp_hd_lep0N | - | 10.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-3313578 | s2eco-dp_ot_s81sl_leaf__t41 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3493535 | s2eco-dp_ot_s81sl_leaf__t73 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3054157 | s2eco-dp_slw_su_c | - | 9.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3995941_pg_36956 | so_3995941_pg_36956 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 5_2_route | 2.5 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv74ebbc00-3484261 | s2eco-col_h10_r1__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv799da6f8-3593051 | s2eco-col_h10_r1__t1 | - | 0.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv86f5e3b9-3485318 | s2eco-col_h10_r1__t1 | - | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-col_h10_r1__t1__cl95b37463__pvce76611c-3604765 | s2eco-col_h10_r1__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3125281-16636 | 3125281 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3133894-27349 | 3133894 | reduce | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv0713a75a-1630000 | s2eco-col_h10_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pv8c197f8e-2073240 | s2eco-col_h9_r0_p1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p1__t1__pvb49c16c8-1986944 | s2eco-col_h9_r0_p1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-2300356 | s2eco-col_h9_r0_p2__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1912008 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3104391_short_156f113ff0 | so_3104391_short_156f113ff0 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r0_p4__t1__pvcc166a6d-1359122 | s2eco-col_h10_r0_p4__t1 | - | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-1466350 | s2eco-col_h10_r2__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-399979 | col_h10_r0_p4__t1 | 5_2_route | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-395862 | col_h10_r0_p4__t1 | 5_2_route | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1537500 | s2eco-col_h10_r1__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1680617 | s2eco-col_h10_r2__t1 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-731079 | s2eco-col_h9_r0_p2__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p1__t1__pva2e3974f-3481540 | s2eco-col_h9_r0_p1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p1__t1__pvb3e2a60a-3724712 | s2eco-col_h9_r0_p1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3384383 | s2eco-col_h9_r0_p4__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | prd-s2eco-col_h9_r0_p5__t1__pvf71da13a-3376372 | s2eco-col_h9_r0_p5__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-2675876 | col_h10_r0_p4__t1 | 5_2_route | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r2__t1__cl8b686b3e-2147840 | col_h10_r2__t1 | abstract_exact | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-351693-10765 | 351693 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r0_p4__t1__pv07945c1e-2620005 | s2eco-col_h10_r0_p4__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h10_r2__t1__clac068e56-2588751 | s2eco-col_h10_r2__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3187023 | s2eco-col_h9_r0_p2__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_4161687_short_2e14828af1 | so_4161687_short_2e14828af1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_4163854_short_b162a9693e | so_4163854_short_b162a9693e | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 5_2_route | 27.8 | drt_violations best 75 last 75 rows 55 | before-window best 110886, window best 75 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 5_2_route | 27.8 | drt_violations best 104018 last 104018 rows 1 | before-window best 104018, window best 104018 | PROGRESS: drt_violations: active iteration at 19033 < best completed total 104018 (in-iter |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 7.8 | overflow best 0.2976 last 0.6086 rows 329 | before-window best 0.8367, window best 0.2976 | PROGRESS: overflow improved 64.4 % in window |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 31.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 39.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 51.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 8.6 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | dpkit-cbf_q01-381031 | cbf_q01 | 5_2_route | 13.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_2_route | 19.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-3807784 | cbn_q01 | postcts_gate_TT | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 12.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 38.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 38.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 4_1_cts | 17.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-1487749 | sle_st_a_v1 | postcts_gate_TT | 12.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-1730771 | sle_st_a_v1 | 5_2_route | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 15.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | stage1 | 28.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 5_2_route | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-1169924 | slw_st_a_v1 | 6_report | 17.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1705788-29693 | 1705788 | - | 12.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-288398-21618 | 288398 | - | 32.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 13.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 33.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 27.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 96.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 95.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | cm_armG_merge | cm_armG_merge | route | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 53.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-1434239 | kv3_pv_v12e | 5_2_route | 11.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-557872 | kv3_pv_v12e | 5_1_grt | 7.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 53.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 34.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 37.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 27.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 27.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 27.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 30.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 38.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 38.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 52.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 4_1_cts | 5.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 5.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t15-3138206 | ot_s81sl_leaf__t15 | 3_3_place_gp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-3319165 | ot_s81sl_leaf__t75 | 4_1_cts | 15.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 72.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-1914176 | s2eco-dp_col_h9_r0_p1__t1 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-1786512 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-214577 | s2eco-dp_col_h9_r0_p2__t1 | s2close.queue | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-1897451 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 2.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t45-3287653 | s2eco-dp_ot_s81sl_leaf__t45 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

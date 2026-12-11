# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 52, 'NO-DATA': 51, 'KEEP': 47, 'PROGRESS': 8, 'PAUSED': 105}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 17.8 | drt_violations best 551 last 838 rows 24 | before-window best 551, window best 838 | NO-PROGRESS: drt_violations best 838 vs 551 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1820624 | ot_s81sl_leaf__t32 | 3_3_place_gp | 8.6 | overflow best 0.2992 last 0.31 rows 1341 | before-window best 0.3028, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3028 before window: < 2 % in 6 h | CANCELLED |
| intel2 | dpkit-ot_s81sl_leaf__t75-467541 | ot_s81sl_leaf__t75 | 3_3_place_gp | 12.6 | overflow best 0.2163 last 0.3282 rows 1472 | before-window best 0.2163, window best 0.231 | NO-PROGRESS: overflow best 0.231 vs 0.2163 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-ot_s81sl_leaf__t8-1768461 | ot_s81sl_leaf__t8 | 3_3_place_gp | 8.6 | overflow best 0.2998 last 0.6042 rows 948 | before-window best 0.2998, window best 0.2999 | NO-PROGRESS: overflow best 0.2999 vs 0.2998 before window: < 2 % in 6 h | CANCELLED |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3634318 | cbf_q00 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3914614 | cbn_q01 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (279/280 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-1954831 | kv3_hg_v3 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2785580 | kv3_pc_v1 | 5_2_route | 3.5 | drt_violations best 75925 last 75925 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t47-2426852 | ot_s81sl_leaf__t47 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2514372 | ot_s81sl_leaf__t54 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (290/290 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (285/285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1367132-390 | 1367132 | s2close.queue | 4.6 | last meaningful line 4.5 h ago (106/106 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-2380330-362 | 2380330 | s2close.queue | 3.8 | last meaningful line 3.8 h ago (14/14 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q00__cl622f65d2-617024 | s2eco-dp_cbn_q00 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-3289760 | s2eco-dp_ot_s81sl_leaf__t65 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3472770 | s2eco-dp_ot_s81sl_leaf__t71 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2966261_ff_3842 | so_2966261_ff_3842 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2966261_tt_3842 | so_2966261_tt_3842 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2966667_ff_65492 | so_2966667_ff_65492 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_2966667_tt_65492 | so_2966667_tt_65492 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | cm_armA_merge | cm_armA_merge | route | 2.5 | last meaningful line 2.3 h ago (73/74 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-4169694 | kv3_pc_v1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (294/295 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-4169717 | kv3_pc_v1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (296/297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-4169376 | kv3_pc_v1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3066874 | ot_s81sl_leaf__t65 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2965797-18479 | 2965797 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2965826-32230 | 2965826 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2965910-16460 | 2965910 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2968920-28202 | 2968920 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2977525-27305 | 2977525 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2977526-3177 | 2977526 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2977527-8215 | 2977527 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2977528-26480 | 2977528 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2977529-31194 | 2977529 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3136477-24175 | 3136477 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_hd_spn_end-2967245 | s2eco-dp_hd_spn_end | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | sharp_chatterjee | sharp_chatterjee | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1032529_short_58b2f89439 | so_1032529_short_58b2f89439 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | cm_armB_merge | cm_armB_merge | route | 2.2 | last meaningful line 2.0 h ago (75/76 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 21.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-913871 | sle_st_a_v1 | generate_abstract | 10.5 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (7287/7287 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 5_2_route | 3.2 | last meaningful line 0.2 h ago (304/305 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 14.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-349204-10623 | 349204 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-978029-25717 | 978029 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v1__clbe630b9c-850523 | s2eco-dp_sle_stm_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc1__cl68f9248e__cle683a076-846000 | s2eco-dp_slw_hc1 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc14 | so_239902_ff_72637 | so_239902_ff_72637 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_239902_tt_72637 | so_239902_tt_72637 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | so_250166_ff_81533 | so_250166_ff_81533 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_250166_tt_81533 | so_250166_tt_81533 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_252386_short_278bec47ac | so_252386_short_278bec47ac | generate_abstract | 0.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_311409_ff_56490 | so_311409_ff_56490 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_311409_tt_56490 | so_311409_tt_56490 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_318582_ff_41541 | so_318582_ff_41541 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_318582_tt_41541 | so_318582_tt_41541 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_320887_ff_33869 | so_320887_ff_33869 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_320887_tt_33869 | so_320887_tt_33869 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-1282174 | cbf_q00_s2 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (283/1296 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3180485 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 9.0 | last meaningful line 4.7 h ago (1487/2495 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.8 | overflow best 0.2968 last 0.3105 rows 259 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 8.0 | last meaningful line 0.5 h ago (154/154 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | otc-2986332-11438 | 2986332 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (139/139 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3640918-26636 | 3640918 | stage1 | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-1121956 | cbn_q00 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (7199/7199 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2456300 | kv3_pv_v12e | 3_5_place_dp | 3.1 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 5_2_route | 8.5 | last meaningful line 0.1 h ago (304/305 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1833789-28005 | 1833789 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2392123-29359 | 2392123 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2537814-23487 | 2537814 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2589882-8013 | 2589882 | qwen_compute.t.slw_st_b_v2__pva66d0f22__pv3d7bec84 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3735207-29142 | 3735207 | - | 9.9 |  | NO-DATA: no log found |  |
| epyc8 | placekv-kv3_pv_v4ne_f3-egrt-3413306 | placekv-kv3_pv_v4ne_f3-egrt | grt | 0.1 | last meaningful line 0.0 h ago (49/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-3233560 | s2eco-dp_kv3_hgi_v7 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12e-3361433 | s2eco-dp_kv3_pv_v12e | - | 2.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_st_a_v2__pv30dda31f__pv88773f93-1951035 | s2eco-dp_sle_st_a_v2 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | so_654235_ff_79782 | so_654235_ff_79782 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_tt_79782 | so_654235_tt_79782 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-2761694 | acl | s2close.queue | 1.7 | last meaningful line 1.5 h ago (6/6 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-1209207-15887 | 1209207 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-165433-12446 | 165433 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3287582-24454 | 3287582 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-348059-4164 | 348059 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3611039-14875 | 3611039 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-616252-15880 | 616252 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t14-298065 | s2eco-dp_ot_s81sl_leaf__t14 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl2456157b-4099780 | s2eco-dp_ot_s81sl_leaf__t24 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t39-1922054 | s2eco-dp_ot_s81sl_leaf__t39 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t53__cl958451dd-3552385 | s2eco-dp_ot_s81sl_leaf__t53 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | so_1458490_short_0366c408b1 | so_1458490_short_0366c408b1 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3021843_ff_77724 | so_3021843_ff_77724 | - | 1.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-sle_st_a_v2__pv4242de79-1507622 | sle_st_a_v2 | 6_report | 4.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2576891-0-digest | ot-rb-2576891-0-digest | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-2797015-11439 | 2797015 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-1421379 | s2eco-dp_slw_st_a_v2 | s2close.queue | 2.0 | last meaningful line 1.8 h ago (7/7 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_3246567_short_9b380a23c6 | so_3246567_short_9b380a23c6 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_3575597_short_497cf99b94 | so_3575597_short_497cf99b94 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_3610958_short_0cb618f5c8 | so_3610958_short_0cb618f5c8 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-103832 | col_h9_r0_p1__t1 | 5_1_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3594378 | col_h9_r0_p2__t1 | 5_2_route | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-2914527 | col_h9_r1__t1 | abstract_exact | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3078404-6060 | 3078404 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3140947-27039 | 3140947 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | padrescan_881704 | padrescan_881704 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3050437_short_8a33d5dfda | so_3050437_short_8a33d5dfda | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3088659_short_156f113ff0 | so_3088659_short_156f113ff0 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3091930_ff_68517 | so_3091930_ff_68517 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3091930_tt_68517 | so_3091930_tt_68517 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_99467_short_af88edc7df | so_99467_short_af88edc7df | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3374186 | col_h9_r1__t1 | 5_2_route | 7.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2483223_short_a31e6a0076 | so_2483223_short_a31e6a0076 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv07945c1e-872733 | col_h10_r0_p4__t1 | abstract_exact | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1401139 | col_h9_r0_p1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-446673 | col_h9_r0_p2__t1 | 6_report | 11.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-1408669 | col_h9_r0_p5__t1 | abstract_exact | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3456101-12532 | 3456101 | abstract_exact | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-1711061 | s2eco-dp_col_h9_r1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-921003 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 11.8 | last meaningful line 6.8 h ago (1487/2497 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-914540 | cbn_q01 | 5_2_route | 10.5 | drt_violations best 62589 last 62589 rows 1 | before-window best 62589, window best 62589 | PROGRESS: drt_violations: active iteration at 13498 < best completed total 62589 (in-itera |  |
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 11.7 | last meaningful line 11.5 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 11.54 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 5_2_route | 9.7 | drt_violations best 87 last 148 rows 34 | before-window best 82761, window best 87 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | otc-3536288-21394 | 3536288 | s2close.queue | 9.0 | last meaningful line 8.8 h ago (11/11 lines) | PROGRESS: computing (0.86 cores), quiet 8.77 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 8.9 | last meaningful line 8.8 h ago (9/9 lines) | PROGRESS: computing (0.77 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2821354 | sle_hc2 | 5_1_grt | 7.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | otc-3165698-11150 | 3165698 | s2close.queue | 11.8 | last meaningful line 11.8 h ago (104/104 lines) | PROGRESS: computing (1 cores), quiet 11.75 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 13.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 21.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 21.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 21.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 33.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-2526445-12650 | 2526445 | s2close.queue | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-1507838 | s2eco-dp_kv3_pc | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 16.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 19.0 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-kv3_pv_v6n-3999996 | kv3_pv_v6n | 3_5_place_dp | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01-1439062 | cbf_q01 | 5_2_route | 10.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-1301317 | cbn_q00 | 5_2_route | 10.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1181265 | cbn_q11 | 5_2_route | 10.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbx_q10__cl89936551_h-3577833 | cbx_q10 | 5_2_route | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 20.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-3203542 | sle_st_a_v1 | 5_2_route | 8.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3596639 | sle_st_a_v2 | 5_2_route | 4.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 10.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-2310061 | slw_hc2 | 5_2_route | 9.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-tt_ctlm-3686254 | tt_ctlm | 5_2_route | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1236199-31539 | 1236199 | synth_odb_v | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1310466-6029 | 1310466 | s2close.queue | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3851185-3795 | 3851185 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2235397 | s2eco-dp_kv3_io_cor_v1 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft-3958415 | s2eco-dp_kv3_io_ft | s2close.queue | 8.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft_v1-3959856 | s2eco-dp_kv3_io_ft_v1 | s2close.queue | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD-952230 | s2eco-dp_kv3_sys_SD | - | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD_v1-3967075 | s2eco-dp_kv3_sys_SD_v1 | s2close.queue | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 15.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | ta_baseline | ta_baseline | diag | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1338766 | col_h9_r0_p1__t1 | 5_2_route | 11.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3022443 | col_h9_r0_p2__t1 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-1530849 | col_h9_r0_p3__t1 | 5_2_route | 11.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-3068463 | col_h9_r0_p3__t1 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 45.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-603553 | kv3_pc_v1 | 5_2_route | 5.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1753885 | kv3_pc_v1 | 5_2_route | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 78.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 77.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1953807-21488 | 1953807 | - | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3647886-957 | 3647886 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3824288-11814 | 3824288 | verify_pins | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_hroot-2119610 | s2eco-dp_kv3_hroot | - | 3.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3399657 | s2eco-dp_kv3_pc_v1 | - | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 22.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t23-2974282 | s2eco-dp_ot_s81sl_leaf__t23 | - | 5.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 23.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 23.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 35.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 35.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 16.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 19.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 10.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 16.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 18.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_slw_hc3__clccfc3e6b__pv39aac7a1-4187072 | s2eco-dp_slw_hc3 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-871758 | col_h9_r0_p2__t1 | 5_2_route | 11.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 9.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-815425 | col_h9_r1__t1 | 5_2_route | 7.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 21.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 12.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1428526-14173 | 1428526 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3253007-2191 | 3253007 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3617532-8090 | 3617532 | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-613787-13732 | 613787 | - | 20.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 34.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2656811 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.6 |  | PAUSED: container cgroup is frozen |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-1490138 | s2eco-dp_ot_s81sl_leaf__t10 | - | 3.1 |  | PAUSED: container cgroup is frozen |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 22.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 20.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 16.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 18.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 54.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 50.5 |  | PAUSED: Docker reports the container paused |  |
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

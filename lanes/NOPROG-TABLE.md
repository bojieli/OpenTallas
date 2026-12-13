# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 15:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 48, 'NO-DATA': 38, 'KEEP': 34, 'PROGRESS': 30, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3544785-24463 | 3544785 | signal | 10.6 | repair_TNS best 827224 last 827224 rows 4 | before-window best 832672, window best 827224 | NO-PROGRESS: repair_TNS best 827224 vs 832672 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 8.7 | repair_TNS best 2.16614e+06 last 2.16614e+06 rows 16 | before-window best 2.19515e+06, window best 2.16614e+06 | NO-PROGRESS: repair_TNS best 2.16614e+06 vs 2.19515e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 26.4 | last meaningful line 18.2 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 18.2 h | CANCELLED |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 50.5 | overflow best 0.2268 last 0.4861 rows 4781 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 16.9 | repair_TNS best 954076 last 954076 rows 3 | before-window best 957531, window best 954076 | NO-PROGRESS: repair_TNS best 954076 vs 957531 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 42.8 | overflow best 0.2186 last 0.4084 rows 3194 | before-window best 0.2186, window best 0.3664 | NO-PROGRESS: overflow best 0.3664 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 87.4 | last meaningful line 77.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 8.9 | repair_Violations best 6161 last 6161 rows 6 | before-window best 6161, window best 6161 | NO-PROGRESS: repair_Violations best 6161 vs 6161 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc10 | otc-2956881-11620 | 2956881 | 5_1_grt | 1.3 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 10.6 | last meaningful line 5.0 h ago (50/50 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-3309795 | kv3_hub_Wi | 2_1_floorplan | 0.9 | last meaningful line 0.3 h ago (1423/1423 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 10.6 | drt_violations best 89049 last 89049 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1306007 | ot_s81sl_leaf__t7 | 5_1_grt | 2.7 | last meaningful line 0.8 h ago (283/1304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_1_grt | 10.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-2956037-0-digest | ot-rb-2956037-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-158166-19190 | 158166 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-4177355-31235 | 4177355 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (55/55 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-57553-28377 | 57553 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-61924-27297 | 61924 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4038727 | s2eco-dp_kv3_pc_v1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3489256 | s2eco-dp_kv3_pc_v1 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3803668 | s2eco-dp_ot_s81sl_leaf__t28 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-3811815 | s2eco-dp_ot_s81sl_leaf__t62 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc10 | so_3946115_ff_27458 | so_3946115_ff_27458 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3946115_tt_27458 | so_3946115_tt_27458 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2837166 | s2eco-dp_kv3_pc_v1 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3810396 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-3495810 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | so_100921_ff_81493 | so_100921_ff_81493 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_100921_tt_81493 | so_100921_tt_81493 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 6.8 | drt_violations best 112414 last 112414 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 8.7 | last meaningful line 0.5 h ago (451/452 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 6_report | 16.6 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-1157609 | kv3_sys_c | abstract_exact | 5.7 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1370187-30196 | 1370187 | 5_2_route | 5.3 | drt_violations best 4957 last 4957 rows 3 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 4.7 | last meaningful line 0.4 h ago (449/449 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (10/10 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (14/14 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_native59-3723038 | s2eco-dp_native59 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | so_4110633_pg_39299 | so_4110633_pg_39299 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | abstract_exact | 13.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | abstract_exact | 21.2 | last meaningful line 1.4 h ago (7/7 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | stage1 | 20.1 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | otc-175346-11288 | 175346 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-528476-7640 | 528476 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-798948-20120 | 798948 | session | 3.3 | last meaningful line 0.0 h ago (1040/1040 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6e-3420939 | s2eco-dp_kv3_pv_v6e | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8-2915916 | s2eco-dp_kv3_pv_v8 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-2910238 | s2eco-dp_kv3_pve | s2close.queue | 1.6 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 1.6 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-3042623 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t10-18809 | dsdv_slice_c1x_C__t10 | sdc_lint | 1.9 | last meaningful line 1.9 h ago (1/1 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-154095 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3158596 | dsdv_slice_c1x_C__t4 | 1_1_yosys_canonicalize | 2.1 | last meaningful line 0.3 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t8-3426150 | dsdv_slice_c1x_C__t8 | 1_1_yosys_canonicalize | 2.0 | last meaningful line 0.2 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1051053 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.1 | last meaningful line 1.0 h ago (1376/2382 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 4.3 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 7.6 | last meaningful line 0.7 h ago (389/390 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.6 | last meaningful line 0.1 h ago (1073/1073 lines) | YOUNG: evidence 6.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | abstract_exact | 15.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | s2close.queue | 16.7 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-2693869-20090 | 2693869 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-2918420 | s2eco-dp_ot_s81sl_leaf__t32 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc8 | so_2887537_ff_39812 | so_2887537_ff_39812 | s2close.queue | 1.3 | last meaningful line 1.2 h ago (218/218 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | so_2887537_tt_39812 | so_2887537_tt_39812 | s2close.queue | 1.3 | last meaningful line 1.2 h ago (218/218 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | kvlane_v7pg | kvlane_v7pg | pg_conn | 2.8 | last meaningful line 1.1 h ago (10/10 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-125303-31375 | 125303 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-144381-9058 | 144381 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2304511-1740 | 2304511 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3931579-2159 | 3931579 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 5.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-601498 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2313257_ff_64262 | so_2313257_ff_64262 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2313257_tt_64262 | so_2313257_tt_64262 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_28396_short_4776277f09 | so_28396_short_4776277f09 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_320812_ff_25861 | so_320812_ff_25861 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_320812_tt_25861 | so_320812_tt_25861 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | acl-2735528 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 5_1_grt | 16.9 | last meaningful line 2.0 h ago (328/1334 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2901286 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (1290/1294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-1264755-23826 | 1264755 | 5_1_grt | 7.4 | last meaningful line 3.0 h ago (363/1382 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | abstract_exact | 4.9 | last meaningful line 3.7 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 3.9 | last meaningful line 2.2 h ago (9/9 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | abstract_exact | 5.0 | last meaningful line 3.7 h ago (9/9 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 1.6 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2550088-12996 | 2550088 | stage1 | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 24.2 | drt_violations best 112512 last 112512 rows 1 | before-window best 112512, window best 112512 | PROGRESS: drt_violations: active iteration at 75826 < best completed total 112512 (in-iter |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 15.3 | drt_violations best 10293 last 10293 rows 2 | before-window best 86833, window best 10293 | PROGRESS: drt_violations improved 88.1 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.5 | last meaningful line 6.3 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | otc-3567704-31607 | 3567704 | 5_1_grt | 10.6 | grt_hold_TNS best 1.00764e+06 last 1.00764e+06 rows 17 | before-window best 1.15449e+06, window best 1.00764e+06 | PROGRESS: grt_hold_TNS improved 12.7 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 14.9 | drt_violations best 192 last 194 rows 43 | before-window best 234712, window best 192 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 14.2 | drt_violations best 217 last 255 rows 27 | before-window best 231303, window best 217 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc14 | otc-328504-27514 | 328504 | route | 7.0 | last meaningful line 0.2 h ago (379/379 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-330165-5749 | 330165 | route | 7.0 | last meaningful line 0.2 h ago (364/364 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-330752-19647 | 330752 | route | 7.0 | last meaningful line 0.4 h ago (382/382 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 19.4 | grt_hold_TNS best 357032 last 357032 rows 51 | before-window best 496056, window best 357032 | PROGRESS: grt_hold_TNS improved 28.0 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | run | 19.4 | last meaningful line 0.0 h ago (9282/9282 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 13.1 | drt_violations best 6647 last 6647 rows 3 | before-window best 77211, window best 6647 | PROGRESS: drt_violations improved 91.4 % in window |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 13.1 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 36608 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 13.9 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 53985 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 13.9 | drt_violations best 125889 last 125889 rows 1 | before-window best 125889, window best 125889 | PROGRESS: drt_violations: active iteration at 113778 < best completed total 125889 (in-ite |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 13.7 | drt_violations best 97396 last 97396 rows 1 | before-window best 97396, window best 97396 | PROGRESS: drt_violations: active iteration at 31678 < best completed total 97396 (in-itera |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 2.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 11.1 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best 84057 | PROGRESS: drt_violations: active iteration at 59294 < best completed total 84057 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 11.1 | drt_violations best 86773 last 86773 rows 1 | before-window best 86773, window best 86773 | PROGRESS: drt_violations: active iteration at 46806 < best completed total 86773 (in-itera |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 9.0 | overflow best 0.217 last 0.3904 rows 548 | before-window best 0.3091, window best 0.217 | PROGRESS: overflow improved 29.8 % in window |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 6.0 | last meaningful line 0.1 h ago (367/367 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 8.6 | last meaningful line 8.5 h ago (147/147 lines) | PROGRESS: computing (0.98 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (175/175 lines) | PROGRESS: computing (1 cores), quiet 7.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-902751-25997 | 902751 | route | 6.5 | last meaningful line 0.2 h ago (349/349 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-907127-16704 | 907127 | route | 6.5 | last meaningful line 0.4 h ago (439/439 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 36.2 | last meaningful line 4.6 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 36.5 | last meaningful line 3.5 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 36.2 | last meaningful line 4.8 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | s2close.queue | 36.7 | last meaningful line 2.0 h ago (7/7 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 15.6 | last meaningful line 11.8 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 11.77 h < 12 h: silence is not a stall while the CPU  |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 43.6 |  | PAUSED: container cgroup is frozen |  |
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

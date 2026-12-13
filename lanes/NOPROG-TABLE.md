# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 59, 'NO-DATA': 33, 'KEEP': 36, 'PROGRESS': 25, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3544785-24463 | 3544785 | signal | 9.1 | repair_TNS best 860225 last 860225 rows 7 | before-window best 871111, window best 860225 | NO-PROGRESS: repair_TNS best 860225 vs 871111 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 24.9 | last meaningful line 16.7 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 16.7 h | CANCELLED |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 49.0 | overflow best 0.2268 last 0.4273 rows 4624 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 41.3 | overflow best 0.2186 last 0.4378 rows 3064 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 85.9 | last meaningful line 77.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 7.4 | repair_Violations best 6161 last 6161 rows 7 | before-window best 6247, window best 6161 | NO-PROGRESS: repair_Violations best 6161 vs 6247 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 8.5 | repair_Violations best 6404 last 6404 rows 6 | before-window best 6404, window best 6404 | NO-PROGRESS: repair_Violations best 6404 vs 6404 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1051053 | dsdv_slice_c1x_C__t9 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:62892 -> 10:45595 | GRT-LABEL: DESIGN-FAIL: overflow 45595 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-1658951 | ot_s81sl_leaf__t6 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:49900 -> 10:8664 | GRT-LABEL: DESIGN-FAIL: overflow 8664 at round 10 > 1000 |  |
| epyc10 | acl-2110085 | acl | s2close.queue | 0.5 | last meaningful line 0.5 h ago (52/52 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 9.1 | last meaningful line 3.5 h ago (50/50 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 9.1 | last meaningful line 1.0 h ago (387/388 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-1306042 | ot_s81sl_leaf__t29 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5357/5357 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1306007 | ot_s81sl_leaf__t7 | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_5_place_dp | 9.1 | last meaningful line 0.1 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.0 | last meaningful line 4.8 h ago (99/99 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | otc-1194572-19931 | 1194572 | route | 1.3 | last meaningful line 0.1 h ago (401/401 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1714904-22668 | 1714904 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-1723925-25204 | 1723925 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4038727 | s2eco-dp_kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 6.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3489256 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3803668 | s2eco-dp_ot_s81sl_leaf__t28 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-3811815 | s2eco-dp_ot_s81sl_leaf__t62 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc10 | so_1487031_short_0efa4e982d | so_1487031_short_0efa4e982d | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 7.2 | grt_hold_TNS best 2.52734e+06 last 2.52734e+06 rows 12 | YOUNG: evidence 3.9 h < 6 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2837166 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-32657 | s2eco-dp_ot_s81sl_leaf__t25 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3028563_short_cb0c22260b | so_3028563_short_cb0c22260b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3045993_ff_27699 | so_3045993_ff_27699 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_3045993_tt_27699 | so_3045993_tt_27699 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 5.3 | last meaningful line 0.2 h ago (447/448 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 7.2 | last meaningful line 0.7 h ago (443/444 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-1157609 | kv3_sys_c | 5_2_route | 4.2 | drt_violations best 77666 last 77666 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | otc-1370187-30196 | 1370187 | 5_2_route | 3.8 | drt_violations best 48156 last 48156 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 3.2 | last meaningful line 0.4 h ago (441/442 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (10/10 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-328504-27514 | 328504 | route | 5.5 | last meaningful line 0.2 h ago (371/371 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 5.5 | last meaningful line 0.2 h ago (356/356 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 5.5 | last meaningful line 0.4 h ago (374/374 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_native59-288347 | s2eco-dp_native59 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | generate_abstract | 11.8 | last meaningful line 0.2 h ago (65/65 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | stage1 | 19.7 | last meaningful line 0.7 h ago (3/3 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | stage1 | 18.6 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-2915923-17685 | 2915923 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3036116-5449 | 3036116 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-798948-20120 | 798948 | session | 1.8 | last meaningful line 0.0 h ago (569/569 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-2910238 | s2eco-dp_kv3_pve | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_1285499_pg_97910 | so_1285499_pg_97910 | pg_check | 0.5 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-3042623 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t10-18809 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-154095 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t4-3158596 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t8-3426150 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 6.1 | last meaningful line 0.7 h ago (383/384 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.1 | last meaningful line 0.0 h ago (979/979 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | s2close.queue | 13.8 | last meaningful line 0.6 h ago (6/6 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 6_1_fill | 13.8 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | abstract_exact | 15.2 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.8 | last meaningful line 0.3 h ago (12132/12132 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | ot-rb-2815743-0-digest | ot-rb-2815743-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-4001689-8154 | 4001689 | abstract_exact | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc9 | kvlane_v7pg | kvlane_v7pg | pg_conn | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1028646-4162 | 1028646 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 4.5 | last meaningful line 0.4 h ago (317/317 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-1940431-24782 | 1940431 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-2008648-9314 | 2008648 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-902751-25997 | 902751 | route | 5.0 | last meaningful line 0.2 h ago (303/303 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 5.0 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_hd_ctl-3600634 | s2eco-dp_hd_ctl | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-601498 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2179852 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 9.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-590242 | s2eco-eng__t1 | route | 3.5 | last meaningful line 0.1 h ago (468/468 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | so_2135887_ff_82337 | so_2135887_ff_82337 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_2135887_tt_82337 | so_2135887_tt_82337 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_613061_short_869e27818e | so_613061_short_869e27818e | abstract_exact | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 5_1_grt | 15.4 | last meaningful line 0.5 h ago (328/330 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-2901286 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1264755-23826 | 1264755 | 5_1_grt | 5.9 | last meaningful line 1.5 h ago (363/1376 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | s2close.queue | 5.3 | last meaningful line 5.3 h ago (1/1 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | abstract_exact | 3.4 | last meaningful line 2.2 h ago (9/9 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 2.4 | last meaningful line 0.7 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | abstract_exact | 3.5 | last meaningful line 2.2 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_3872225_ff_31770 | so_3872225_ff_31770 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | so_3872225_tt_31770 | so_3872225_tt_31770 | - | 0.3 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2688676-20961 | 2688676 | stage1x.ot | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 15.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 6.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | abstract_exact | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3149379-21010 | 3149379 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 22.7 | drt_violations best 112512 last 112512 rows 1 | before-window best 112512, window best 112512 | PROGRESS: drt_violations: active iteration at 99544 < best completed total 112512 (in-iter |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 13.8 | drt_violations best 86833 last 86833 rows 1 | before-window best 86833, window best 86833 | PROGRESS: drt_violations: active iteration at 29255 < best completed total 86833 (in-itera |  |
| epyc10 | otc-3567704-31607 | 3567704 | 5_1_grt | 9.1 | grt_hold_TNS best 1.04267e+06 last 1.04267e+06 rows 14 | before-window best 1.19192e+06, window best 1.04267e+06 | PROGRESS: grt_hold_TNS improved 12.5 % in window |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 15.1 | drt_violations best 54 last 54 rows 32 | before-window best 120327, window best 54 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 13.4 | drt_violations best 220 last 280 rows 19 | before-window best 234712, window best 220 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 12.7 | drt_violations best 21110 last 21110 rows 2 | before-window best 231303, window best 21110 | PROGRESS: drt_violations improved 90.9 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 17.9 | grt_hold_TNS best 386246 last 386246 rows 49 | before-window best 542947, window best 386246 | PROGRESS: grt_hold_TNS improved 28.9 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 17.9 | grt_hold_TNS best 844465 last 844465 rows 32 | before-window best 1.02951e+06, window best 844465 | PROGRESS: grt_hold_TNS improved 18.0 % in window |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 11.6 | drt_violations best 77211 last 77211 rows 1 | before-window best 77211, window best 77211 | PROGRESS: drt_violations: active iteration at 14989 < best completed total 77211 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 11.6 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 53892 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 12.4 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 75699 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 12.4 | last meaningful line 1.8 h ago (399/400 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 12.2 | drt_violations best 97396 last 97396 rows 1 | before-window best 97396, window best 97396 | PROGRESS: drt_violations: active iteration at 52121 < best completed total 97396 (in-itera |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 15.4 | grt_hold_TNS best 985191 last 985191 rows 17 | before-window best 1.09218e+06, window best 985191 | PROGRESS: grt_hold_TNS improved 9.8 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 15.4 | last meaningful line 0.0 h ago (608/608 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 9.6 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best 84057 | PROGRESS: drt_violations: active iteration at 77103 < best completed total 84057 (in-itera |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 9.5 | drt_violations best 86773 last 86773 rows 1 | before-window best 86773, window best 86773 | PROGRESS: drt_violations: active iteration at 78414 < best completed total 86773 (in-itera |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 7.5 | overflow best 0.217 last 0.4638 rows 399 | before-window best 0.6352, window best 0.217 | PROGRESS: overflow improved 65.8 % in window |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 7.1 | last meaningful line 7.0 h ago (147/147 lines) | PROGRESS: computing (1 cores), quiet 7 h < 12 h: silence is not a stall while the CPU work |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (175/175 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 34.7 | last meaningful line 3.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 35.0 | last meaningful line 2.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 34.7 | last meaningful line 3.2 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | s2close.queue | 35.2 | last meaningful line 0.5 h ago (7/7 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.1 | last meaningful line 10.3 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 10.27 h < 12 h: silence is not a stall while the CPU  |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 42.1 |  | PAUSED: container cgroup is frozen |  |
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

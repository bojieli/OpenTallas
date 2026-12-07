# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 10, 'KEEP': 2, 'PROGRESS': 5, 'PAUSED': 381}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 11.4 | drt_violations best 140936 last 140936 rows 1 | before-window best 140936, window best 140936 | NO-PROGRESS: drt_violations best 140936 vs 140936 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX3-SERDES decides;  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 15.4 | last meaningful line 12.7 h ago (247/248 lines) | NO-PROGRESS: no new non-iteration log line for 12.7 h | REPORT-ONLY: lane-own kit (CODEX3-HEADCLK decides; |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-4107152 | ot_s81sl_leaf__t53 | 5_1_grt | 6.2 | grt rounds 2 overflow 5:18695 -> 10:5537 | GRT-LABEL: DESIGN-FAIL: overflow 5537 at round 10 > 1000 |  |
| epyc10 | otc-3108520-29656 | 3108520 | pg_check | 0.6 | last meaningful line 0.1 h ago (2012/2012 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4190773-26964 | 4190773 | 5_2_route | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1604732-3079 | 1604732 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (261/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0c__t1-1890348 | ot_s81_spine_h9r0c__t1 | 5_2_route | 5.2 | drt_violations best 219 last 219 rows 5 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-1232649-8113 | 1232649 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (268/270 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | drdfull_kv_site_route_ck | drdfull_kv_site_route_ck | combo | 0.0 | last meaningful line 0.0 h ago (283/1300 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1236096-436 | 1236096 | 5_2_route | 1.0 | last meaningful line 0.2 h ago (1291/1292 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 3.7 | last meaningful line 0.1 h ago (307/308 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-2809592 | kv3_hgi | 5_1_grt | 3.7 | last meaningful line 0.3 h ago (308/1319 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-751148 | col_h9_r2__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-2076468 | col_h9_r1__t1 | 3_3_place_gp | 1.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 39.7 | drt_violations best 11 last 11 rows 37 | before-window best 8881, window best 11 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | otc-3670631-7840 | 3670631 | 5_1_grt | 0.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 10.5 | drt_violations best 97918 last 97918 rows 1 | before-window best 97918, window best 97918 | PROGRESS: drt_violations: active iteration at 60889 < best completed total 97918 (in-itera |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 31.2 | drt_violations best 901 last 7486 rows 18 | before-window best 3747, window best 901 | PROGRESS: drt_violations improved 76.0 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-1172694 | ot_s81sl_leaf__t66 | 5_1_grt | 4.3 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | ap-ageom-kw-seqhost--t1-dump-3329005 | seqhost--t1-dump | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-hd_lep0N-1442041 | hd_lep0N | 4_1_cts | 6.9 | last meaningful line 0.0 h ago (1095/1095 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 3.8 | last meaningful line 0.7 h ago (267/268 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_3_place_gp | 5.6 | overflow best 0.3366 last 0.7762 rows 100 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2861767 | kv3_pc | 3_5_place_dp | 6.1 | last meaningful line 0.3 h ago (159/159 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1622136 | kv3_pc | 3_5_place_dp | 6.8 | last meaningful line 1.0 h ago (45/45 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1719512 | kv3_pc_v1 | 3_5_place_dp | 6.7 | last meaningful line 0.8 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_5_place_dp | 6.2 | last meaningful line 0.5 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_3_place_gp | 6.1 | overflow best 0.7343 last 0.7343 rows 23 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3853647 | kv3_pc_v1 | 3_5_place_dp | 8.1 | last meaningful line 0.8 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_3_place_gp | 6.2 | overflow best 0.0992 last 0.0992 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | postplace_setup | 11.2 | last meaningful line 0.2 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3671502 | kv3_pc_v1 | 3_5_place_dp | 8.2 | last meaningful line 1.0 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 3_5_place_dp | 11.4 | last meaningful line 2.8 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 3_5_place_dp | 11.2 | last meaningful line 2.8 h ago (68/68 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 3_5_place_dp | 11.3 | last meaningful line 3.3 h ago (67/67 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | postplace_setup | 11.2 | last meaningful line 0.0 h ago (39/39 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_3_place_gp | 6.1 | overflow best 0.7703 last 0.7722 rows 16 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v3-2926020 | kv3_pc_v3 | 3_3_place_gp | 6.1 | overflow best 0.1936 last 0.1936 rows 40 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v2-2225076 | kv3_pv_v2 | 3_5_place_dp | 4.6 | last meaningful line 0.5 h ago (143/143 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v2e-3120325 | kv3_pv_v2e | rtl_lint | 0.5 | last meaningful line 0.3 h ago (11/11 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v3n-3557812 | kv3_pv_v3n | 3_5_place_dp | 4.0 | last meaningful line 0.2 h ago (107/107 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v6n-2921913 | kv3_pv_v6n | 3_5_place_dp | 6.1 | last meaningful line 0.5 h ago (159/159 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pv_v6ne-1201679 | kv3_pv_v6ne | 3_3_place_gp | 3.1 | overflow best 0.4495 last 0.4574 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-557749 | ot_s81sl_leaf__t24 | 3_3_place_gp | 3.5 | overflow best 0.2996 last 0.5029 rows 189 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 4.0 | overflow best 0.3157 last 0.488 rows 116 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 6.7 | overflow best 0.3017 last 0.4461 rows 199 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 7.2 | overflow best 0.2974 last 0.5038 rows 239 | before-window best 0.6304, window best 0.2974 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 5_2_route | 6.2 | drt_violations best 23878 last 23878 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-3316826 | ot_s81sl_leaf__t43 | 5_1_grt | 4.1 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 3.8 | overflow best 0.3016 last 0.6273 rows 255 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 21.4 | drt_violations best 11 last 11 rows 55 | before-window best 13, window best 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 3.9 | overflow best 0.2978 last 0.5706 rows 153 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-3329560 | serdes__t15 | 3_3_place_gp | 5.9 | overflow best 0.8334 last 0.8408 rows 51 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t3-2928410 | serdes__t3 | 3_5_place_dp | 6.1 | last meaningful line 0.4 h ago (36/36 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 24.5 | drt_violations best 34402 last 34402 rows 2 | before-window best 125971, window best 34402 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 6.6 | last meaningful line 1.3 h ago (98/98 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2889873 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 6.1 | last meaningful line 3.0 h ago (83/83 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 3.4 | overflow best 0.2318 last 0.2318 rows 39 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2231438 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.6 | last meaningful line 0.5 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 6.1 | last meaningful line 1.5 h ago (70/70 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 10.0 | last meaningful line 0.2 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 7.2 | LEC last write 1.2 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1489013-18486 | 1489013 | run | 15.3 | last meaningful line 8.0 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1489658-20825 | 1489658 | merged_3 | 15.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2022615-17364 | 2022615 | 3_3_place_gp | 6.6 | overflow best 0 last 0.0983 rows 361 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2596238-6847 | 2596238 | 4_1_cts | 0.8 | last meaningful line 0.5 h ago (55/55 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2715993-3742 | 2715993 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3185750-23467 | 3185750 | a | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3375042-28074 | 3375042 | a | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3957821-18745 | 3957821 | cov | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-79429-22969 | 79429 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 15.8 | drt_violations best 143049 last 143049 rows 1 | before-window best 143049, window best 143049 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-906821-13489 | 906821 | 4_1_cts | 3.3 | repair_Violations best 24409 last 24409 rows 138 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0--3328334 | ppr-dpkit-kv3_pc_v1 | tcl | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-ot_s81sl_leaf__t60-2793009-4145282 | ppr-dpkit-ot_s81sl_leaf__t60-2793009 | 5_2_route | 0.1 | drt_violations best 11 last 11 rows 55 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | so_67562_ff_14975 | so_67562_ff_14975 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | so_67562_tt_14975 | so_67562_tt_14975 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | so_67676_ff_50537 | so_67676_ff_50537 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | so_67676_tt_50537 | so_67676_tt_50537 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3251418 | cbn_q00 | 5_2_route | 3.8 | last meaningful line 0.0 h ago (155/155 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-3955975 | col_h10_r0_p1__t1 | 2_1_floorplan | 1.3 | repair_Viol best 3306 last 3306 rows 697 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h10_r0_p4__t1__pvd11cc58b-4012339 | col_h10_r0_p4__t1 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.3 h ago (146/146 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-934580 | col_h9_r1__t1 | 1_2_yosys | 0.6 | last meaningful line 0.3 h ago (233/233 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1918585 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 2.2 | last meaningful line 0.8 h ago (133/133 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 2.4 | last meaningful line 2.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 5_2_route | 2.9 | last meaningful line 0.0 h ago (256/257 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_spn_wshim_rx-2608649 | hd_spn_wshim_rx | 5_2_route | 1.9 | last meaningful line 0.5 h ago (237/238 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hg_v1p2-1058603 | kv3_hg_v1p2 | 4_1_cts | 4.9 | last meaningful line 0.0 h ago (7029/7029 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-740479 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (72/72 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-680379 | kv3_hgi_v1 | 1_2_yosys | 0.7 | last meaningful line 0.3 h ago (317/317 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-676340 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.2 h ago (490/490 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_hgi_v8-665042 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9502 last 0.9502 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-306816 | kv3_pc_v1 | 3_5_place_dp | 3.1 | last meaningful line 0.5 h ago (54/54 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (7505/7506 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pv_v4n-3301908 | kv3_pv_v4n | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (6454/6454 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-1215218 | kv3_sys_c | rtl_lint | 0.4 | last meaningful line 0.2 h ago (26/26 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | rtl_lint | 0.6 | last meaningful line 0.5 h ago (26/26 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_2_route | 5.2 | last meaningful line 0.0 h ago (153/153 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-744837 | ot_s81sl_leaf__t2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (121/121 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-802128 | ot_s81sl_leaf__t23 | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2158291 | ot_s81sl_leaf__t36 | 5_1_grt | 4.4 | last meaningful line 0.2 h ago (275/1280 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1279432 | ot_s81sl_leaf__t55 | 4_1_cts | 2.5 | last meaningful line 0.2 h ago (296/296 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1650365 | ot_s81sl_leaf__t55 | 5_1_grt | 4.6 | last meaningful line 0.2 h ago (275/1280 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (9031/9031 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (8497/8497 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-1995689 | ot_s81sl_leaf__t67 | 3_3_place_gp | 10.1 | overflow best 0.2092 last 0.2386 rows 984 | before-window best 0.3147, window best 0.2092 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (252/252 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 4.7 | last meaningful line 1.3 h ago (7203/7203 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 5.1 | last meaningful line 1.0 h ago (9171/9171 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-4136238 | slw_su_l1 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (159/159 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_b-1655081 | hgiw-m_b | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_b-1671071 | hgiw-m_b | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_b-1823452 | hgiw-m_b | g_y125.otrun | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_x4-1676711 | hgiw-m_x4 | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_x4-1824397 | hgiw-m_x4 | g_y125.otrun | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_x6-1660648 | hgiw-m_x6 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_x6-1677342 | hgiw-m_x6 | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_xy2-1663939 | hgiw-m_xy2 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_xy2-1680262 | hgiw-m_xy2 | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_xy4-1666396 | hgiw-m_xy4 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_xy4-1683031 | hgiw-m_xy4 | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_y125-1668779 | hgiw-m_y125 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | hgiw-m_y125-1685851 | hgiw-m_y125 | g_xy4.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | layers-hg-d1r-1466119 | layers-hg-d1r | g1r.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | layers-hg-f1r-1466758 | layers-hg-f1r | g1r.otrun | 0.2 | last meaningful line 0.1 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | layers-pv-d1r-1722401 | layers-pv-d1r | g1r.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | layers-pv-f1r-1467196 | layers-pv-f1r | g1r.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1032781-30141 | 1032781 | 5_2_route | 2.6 | last meaningful line 1.3 h ago (264/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1191183-4606 | 1191183 | drv | 0.4 | last meaningful line 0.3 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1321225-11257 | 1321225 | route | 0.3 | last meaningful line 0.2 h ago (17/17 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1761773-27418 | 1761773 | 2_1_floorplan | 0.1 | last meaningful line 0.1 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1762944-10082 | 1762944 | chain-e2-from-access | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-1873319-8597 | 1873319 | chain-e2-from-access | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2386266-14398 | 2386266 | shorts | 8.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 1.9 | last meaningful line 0.7 h ago (280/281 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-3077351-27382 | 3077351 | drv | 1.7 | last meaningful line 1.5 h ago (18/18 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-460310-31867 | 460310 | dump_FF_min | 0.8 | last meaningful line 0.5 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-460312-19387 | 460312 | dump_FF_min | 0.8 | last meaningful line 0.5 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-834148-13383 | 834148 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ppr-dpkit-dsdv_slice_lepw_mus_C__t1-1497384-1487009 | ppr-dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | qcdrtmass-cl19-SY2f | qcdrtmass-cl19-SY2f | SY2f | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | so_3470124_short_39be35f2bc | so_3470124_short_39be35f2bc | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 20.3 | drt_violations best 7284 last 7284 rows 3 | before-window best 64714, window best 7284 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-1249307 | col_h9_r2__t1 | 3_5_place_dp | 1.5 | last meaningful line 0.2 h ago (150/150 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-983901 | dsdv_slice_c1x_C__t10 | 3_4_place_resized | 9.4 | last meaningful line 0.0 h ago (39/39 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 3.5 | last meaningful line 1.8 h ago (146/146 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 21.0 | drt_violations best 54750 last 54750 rows 1 | before-window best 54750, window best 54750 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kit-167685 | kit | 5_1_grt | 6.1 | last meaningful line 3.0 h ago (290/1298 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v6-3824311 | kv3_hgi_v6 | 2_4_floorplan_pdn | 2.0 | last meaningful line 0.5 h ago (520/520 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 19.4 | last meaningful line 0.5 h ago (4902/4902 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-1943961 | ot_s81_spine_h9r0a__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-1945062 | ot_s81_spine_h9r0b1__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r1__t1-2443772 | ot_s81_spine_h9r1__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (217/217 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-2461082 | ot_s81_spine_h9r2__t1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (177/177 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-1916538 | ot_s81sl_kv_leaf__t3 | 3_5_place_dp | 5.2 | last meaningful line 0.1 h ago (49/49 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2137198 | ot_s81sl_leaf__t11 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5592/5592 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-1433285 | ot_s81sl_leaf__t25 | 3_3_place_gp | 1.5 | overflow best 0.305 last 0.6003 rows 55 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (225/225 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-1314960 | ot_s81sl_leaf__t53 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t58-1649181 | ot_s81sl_leaf__t58 | 3_3_place_gp | 5.3 | overflow best 0.2983 last 0.4534 rows 336 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 3_3_place_gp | 1.3 | last meaningful line 0.0 h ago (65/65 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 3_3_place_gp | 3.3 | overflow best 0.196 last 0.2495 rows 113 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_FF | 20.4 | last meaningful line 0.5 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | postcts_gate_FF | 21.1 | last meaningful line 0.3 h ago (111526/111526 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 19.6 | last meaningful line 1.0 h ago (158/158 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 9.7 | drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 20.6 | drt_violations best 13782 last 13782 rows 3 | before-window best 94373, window best 13782 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | postcts_gate_TT | 20.6 | last meaningful line 0.7 h ago (43/43 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 20.6 | last meaningful line 0.5 h ago (292/293 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_FF | 19.2 | last meaningful line 0.5 h ago (37/37 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 11.0 | last meaningful line 3.8 h ago (86/86 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (8723/8723 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 5.8 | last meaningful line 0.2 h ago (86/86 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2936124 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 6.7 | last meaningful line 2.3 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 7.7 | overflow best 0.2952 last 0.3058 rows 168 | before-window best 0.8421, window best 0.2952 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 20.2 | drt_violations best 67157 last 67157 rows 1 | before-window best 67157, window best 67157 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 6.9 | last meaningful line 0.7 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1571921-17309 | 1571921 | pgtop | 0.3 | last meaningful line 0.2 h ago (11/11 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-291490-19469 | 291490 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-381937-4664 | 381937 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 11.9 | last meaningful line 0.3 h ago (1198/1198 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | phscan-2111668 | phscan | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-otc-381937-4664-1596158 | ppr-otc-381937-4664 | tcl | 0.2 | last meaningful line 0.2 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2214740_short_8b17995155 | so_2214740_short_8b17995155 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2214762_short_ec8e457d97 | so_2214762_short_ec8e457d97 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | so_2214799_short_5a662c5027 | so_2214799_short_5a662c5027 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-ageom-kw-col-h9-r2--t1--clce45cab5--pvb6ec679e-dump-3488407 | col-h9-r2--t1--clce45cab5--pvb6ec679e-dump | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | congclass-leaf_t53-b9r-3024831 | congclass-leaf_t53-b9r | grt | 0.2 | last meaningful line 0.0 h ago (53/54 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | congclass-lepw-b9r-3023718 | congclass-lepw-b9r | grt | 0.2 | last meaningful line 0.0 h ago (47/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | congclass-su_c_cl92-b9r-3026690 | congclass-su_c_cl92-b9r | grt | 0.2 | last meaningful line 0.0 h ago (51/52 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 11.2 | drt_violations best 82628 last 82628 rows 1 | before-window best 82628, window best 82628 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2744397 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.8821 last 0.8962 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 4_1_cts | 1.3 | last meaningful line -0.0 h ago (1504/1504 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.7 h ago (72/82 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-66550 | col_h9_r1__t1 | 3_5_place_dp | 1.4 | repair_Violations best 0 last 0 rows 23 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-771688 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4697 last 0.4742 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-803971 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4669 last 0.4708 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-535421 | col_h9_r2__t1 | 3_3_place_gp | 1.2 | overflow best 0.4213 last 0.4213 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-751114 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4626 last 0.4703 rows 6 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-325337 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.1986 last 0.1986 rows 37 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-751348 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4413 last 0.4497 rows 16 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-928319 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.5199 last 0.5199 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-824246 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.472 last 0.4759 rows 7 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-389065 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.3096 last 0.3096 rows 33 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-757234 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4661 last 0.4735 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-169259 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.2367 last 0.2367 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb3258867-773358 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4661 last 0.4753 rows 14 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-399301 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.3968 last 0.4241 rows 26 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-549307 | col_h9_r2__t1 | 3_3_place_gp | 1.2 | overflow best 0.4661 last 0.4725 rows 10 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 5_3_fillcell | 10.4 | last meaningful line 0.4 h ago (48/48 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-754695 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.448 last 0.4538 rows 10 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v1__cl42bc8b12-1201748 | kv3_hgi_v1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.5 h ago (486/486 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v3-2101242 | kv3_hgi_v3 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.6 h ago (502/502 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 3_4_place_resized | 3.6 | last meaningful line 0.5 h ago (306/306 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 4_1_cts | 3.6 | last meaningful line 0.6 h ago (4763/4763 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pv_v12-2388697 | kv3_pv_v12 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-4190265 | ot_s81sl_leaf__t21 | 3_3_place_gp | 3.6 | overflow best 0.2995 last 0.419 rows 347 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-395708 | ot_s81sl_leaf__t35 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (417/417 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3940514 | ot_s81sl_leaf__t44 | 3_3_place_gp | 3.6 | overflow best 0.2978 last 0.5935 rows 281 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 3_3_place_gp | 1.4 | overflow best 0.5603 last 0.5603 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-serdes__t15__cla2127225-2546559 | serdes__t15 | 3_5_place_dp | 1.9 | repair_Violations best 0 last 0 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-sle_su_c-3602731 | sle_su_c | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 5.8 | last meaningful line 1.0 h ago (287/288 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_2_route | 4.5 | last meaningful line 0.5 h ago (265/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-303630 | slw_su_c | 5_1_grt | 4.5 | grt rounds 2 overflow 5:20648 -> 10:14535 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | drdfull_kv_fix_route_prep | drdfull_kv_fix_route_prep | STATUS | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | drdfull_s81_route_prep | drdfull_s81_route_prep | STATUS | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_b-3065246 | hgiw-m_b | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_b-3078485 | hgiw-m_b | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_x4-3068217 | hgiw-m_x4 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_x4-3081391 | hgiw-m_x4 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_x6-3070519 | hgiw-m_x6 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_x6-3083090 | hgiw-m_x6 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_xy2-3072462 | hgiw-m_xy2 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_xy2-3085535 | hgiw-m_xy2 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_xy4-3074618 | hgiw-m_xy4 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_xy4-3087244 | hgiw-m_xy4 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_y125-3078366 | hgiw-m_y125 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | hgiw-m_y125-3088588 | hgiw-m_y125 | m_y125.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 7.9 | LEC last write 1.1 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1795676-24544 | 1795676 | 5_2_route | 0.8 | last meaningful line 0.5 h ago (148/148 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (1143/1143 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-end64-controller-v2 | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 1.9 | last meaningful line 1.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2630807-31046 | 2630807 | signoff | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2999658-3551 | 2999658 | signoff | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3002603-8969 | 3002603 | signoff | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3257904-31902 | 3257904 | 3_5_place_dp | 4.8 | last meaningful line 0.8 h ago (72/72 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3301552-2778 | 3301552 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (269/270 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-332794-29005 | 332794 | 3_3_place_gp | 4.5 | overflow best 0 last 0.863 rows 96 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3361188-15327 | 3361188 | 3_5_place_dp | 4.8 | last meaningful line 0.8 h ago (73/73 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3394367-4439 | 3394367 | chain-e0 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3394886-21290 | 3394886 | chain-e0 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-580789-17279 | 580789 | 3_3_place_gp | 4.4 | overflow best 0 last 0.9819 rows 49 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | phscan-3359493 | phscan | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_2095091_short_e1f049cb58 | so_2095091_short_e1f049cb58 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_2199500_ff_1193 | so_2199500_ff_1193 | signoff | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_2199500_tt_1193 | so_2199500_tt_1193 | signoff | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_2857359_ff_68195 | so_2857359_ff_68195 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_2857359_tt_68195 | so_2857359_tt_68195 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3015770_ff_78705 | so_3015770_ff_78705 | signoff | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3015770_tt_78705 | so_3015770_tt_78705 | signoff | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3335946_short_6401fd8910 | so_3335946_short_6401fd8910 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | so_3375825_short_e37e2c7d6a | so_3375825_short_e37e2c7d6a | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2068888 | col_h10_r0_p1__t1 | 2_1_floorplan | 1.1 | repair_Viol best 3306 last 3306 rows 1401 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2057585 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.5 h ago (145/145 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1604149 | col_h10_r0_p4__t1 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.7482 last 0.7551 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2070224 | col_h10_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.47 last 0.47 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2064817 | col_h10_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.4648 last 0.4648 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1645849 | col_h9_r1__t1 | 3_3_place_gp | 1.3 | overflow best 0.4561 last 0.4587 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-1607884 | col_h9_r1__t1 | 3_3_place_gp | 1.3 | overflow best 0.4561 last 0.4578 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1620292 | col_h9_r1__t1 | 3_3_place_gp | 1.3 | overflow best 0.4566 last 0.4581 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-3661632 | col_h9_r1__t1 | 1_2_yosys | 0.5 | last meaningful line 0.2 h ago (128/128 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1634427 | col_h9_r1__t1 | 3_3_place_gp | 1.3 | overflow best 0.4565 last 0.4585 rows 14 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2159205 | col_h9_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.5247 last 0.5247 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2875449 | col_h9_r1__t1 | 2_3_floorplan_tapcell | 0.9 | last meaningful line 0.2 h ago (38/38 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3699230 | col_h9_r1__t1 | 1_2_yosys | 0.5 | last meaningful line 0.2 h ago (191/191 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2156375 | col_h9_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.5237 last 0.5237 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3663388 | col_h9_r1__t1 | 1_2_yosys | 0.5 | last meaningful line 0.2 h ago (74/74 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2175133 | col_h9_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.5247 last 0.5247 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3800177 | col_h9_r1__t1 | 1_2_yosys | 0.5 | last meaningful line 0.2 h ago (251/251 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-2053326 | col_h9_r1__t1 | 3_3_place_gp | 1.1 | overflow best 0.462 last 0.462 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2060103 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4681 last 0.4681 rows 3 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1638664 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.2375 last 0.2375 rows 35 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-2069708 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4688 last 0.4715 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-1636497 | col_h9_r2__t1 | 3_3_place_gp | 1.3 | overflow best 0.3955 last 0.4058 rows 29 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2061212 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4633 last 0.4713 rows 9 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2228664 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4636 last 0.4741 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-2058341 | col_h9_r2__t1 | 3_3_place_gp | 1.1 | overflow best 0.4661 last 0.4747 rows 13 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | sdc_lint | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 0.7 h ago (134/134 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 2.2 | last meaningful line 2.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4479/4479 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (62/62 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (5578/5578 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 1.3 | last meaningful line 0.5 h ago (6276/6276 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi-3487745 | kv3_hgi | 3_1_place_gp_skip_io | 2.1 | overflow best 0.5809 last 0.6006 rows 18 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3524073 | kv3_hgi_v2 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.5 h ago (502/502 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v4-97478 | kv3_hgi_v4 | 3_4_place_resized | 3.6 | last meaningful line 0.5 h ago (267/267 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v7-115708 | kv3_hgi_v7 | 3_4_place_resized | 3.6 | last meaningful line 0.5 h ago (284/284 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v7-3501816 | kv3_hgi_v7 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.5 h ago (512/512 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hub_C-2725174 | kv3_hub_C | 2_1_floorplan | 2.3 | last meaningful line 1.7 h ago (1426/1426 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hub_C-3218527 | kv3_hub_C | 2_1_floorplan | 2.2 | last meaningful line 1.5 h ago (1425/1425 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hub_C-3236485 | kv3_hub_C | 2_1_floorplan | 2.2 | last meaningful line 1.5 h ago (1426/1426 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hub_C-876092 | kv3_hub_C | 2_1_floorplan | 1.5 | last meaningful line 0.7 h ago (1425/1425 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-630890 | kv3_pc | 3_3_place_gp | 3.3 | overflow best 0.7481 last 0.7481 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-1987386 | kv3_pc_v1 | 3_3_place_gp | 2.7 | overflow best 0.5569 last 0.5569 rows 28 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-2039926 | kv3_pc_v1 | 3_3_place_gp | 2.6 | last meaningful line 0.2 h ago (87/87 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-673870 | kv3_pc_v1 | 3_1_place_gp_skip_io | 3.3 | overflow best 0.23 last 0.23 rows 41 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-3127724 | kv3_pv_v12e | 3_1_place_gp_skip_io | 2.2 | overflow best 0.7944 last 0.822 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v5-3691539 | kv3_pv_v5 | rtl_lint | 0.5 | last meaningful line 0.2 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 3_3_place_gp | 4.9 | overflow best 0.2959 last 0.3373 rows 239 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1602345 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (263/267 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b2__t1-1617760 | ot_s81_spine_h9r0b2__t1 | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (264/1273 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | 5_2_route | 4.9 | last meaningful line 0.0 h ago (254/254 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r2__t1-1296545 | ot_s81_spine_h9r2__t1 | abstract_exact | 5.1 | last meaningful line 0.0 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 6.8 | last meaningful line 0.5 h ago (889/889 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-4027797 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.2 | last meaningful line 0.2 h ago (73/73 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1695555 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 1.2 | last meaningful line 0.4 h ago (143/143 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (9282/9283 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 3.6 | overflow best 0.3048 last 0.624 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 4_1_cts | 4.8 | last meaningful line 0.0 h ago (8196/8196 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 3.2 | overflow best 0.3083 last 0.4656 rows 68 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (264/265 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (366/366 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (282/282 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-413087 | ot_s81sl_leaf__t29 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-1671609 | ot_s81sl_leaf__t31 | 3_3_place_gp | 4.9 | overflow best 0.3065 last 0.3889 rows 110 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-2850065 | ot_s81sl_leaf__t38 | 3_3_place_gp | 6.4 | overflow best 0.3032 last 0.5444 rows 306 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-2052466 | ot_s81sl_leaf__t40 | 5_1_grt | 2.6 | last meaningful line 0.2 h ago (271/1279 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.799 last 0.8342 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (8355/8356 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1242715 | ot_s81sl_leaf__t52 | 3_3_place_gp | 3.1 | overflow best 0.3065 last 0.7269 rows 242 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1469574 | ot_s81sl_leaf__t56 | 4_1_cts | 5.0 | last meaningful line 0.0 h ago (8818/8818 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 3_3_place_gp | 1.1 | last meaningful line 0.5 h ago (233/233 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763726 | ot_s81sl_leaf__t74 | 5_1_grt | 4.8 | last meaningful line 0.5 h ago (155/155 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2920508 | ot_s81sl_leaf__t74 | generate_abstract | 6.3 | last meaningful line 0.6 h ago (72/72 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2597945 | ot_s81sl_leaf__t9 | 4_1_cts | 4.3 | last meaningful line 0.0 h ago (8274/8274 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-phy__t1-2352749 | phy__t1 | 5_3_fillcell | 6.6 | last meaningful line 0.2 h ago (29/29 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t13-2993442 | serdes__t13 | 4_1_cts | 0.8 | last meaningful line 0.4 h ago (280/280 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t16-3073154 | serdes__t16 | 1_2_yosys | 0.8 | last meaningful line 0.2 h ago (234/234 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 4.5 | last meaningful line 0.5 h ago (275/276 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | 5_2_route | 25.2 | last meaningful line 0.0 h ago (275/275 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 6.5 | overflow best 0.2983 last 0.4633 rows 228 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 6.6 | overflow best 0.1969 last 0.1969 rows 43 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 2.7 | overflow best 0.8304 last 0.8304 rows 20 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2439750 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (1272/1272 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-626556 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 3.3 | last meaningful line 0.5 h ago (122/122 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 5.6 | overflow best 0.4026 last 0.4026 rows 38 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | hgiw-m_x4-254197 | hgiw-m_x4 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | hgiw-m_x6-256430 | hgiw-m_x6 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | hgiw-m_xy2-257910 | hgiw-m_xy2 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | hgiw-m_xy4-258265 | hgiw-m_xy4 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | hgiw-m_y125-259047 | hgiw-m_y125 | m_x4.otrun | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | layers-hg-d1-3817490 | layers-hg-d1 | d125.otrun | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | layers-leaft3-a1-3837223 | layers-leaft3-a1 | b1.otrun | 0.5 | last meaningful line 0.3 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1639557-11742 | 1639557 | 3_5_place_dp | 4.9 | last meaningful line 0.2 h ago (25/25 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-165139-10394 | 165139 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-263144-28002 | 263144 | 5_2_route | 5.6 | drt_violations best 13 last 13 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2878154-10305 | 2878154 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2915686-955 | 2915686 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_2 | 14.5 | last meaningful line 0.3 h ago (362/362 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-452760-20271 | 452760 | chain-e5 | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-557008-364 | 557008 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-dpkit-cbf_q00_s2-3515406-512289 | ap-render-dpkit-cbf_q00_s2-3515406 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ap-render-dpkit-ot_s81sl_leaf__t51-2966409-381559 | ap-render-dpkit-ot_s81sl_leaf__t51-2966409 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-cbf_q00_s2-3515406 | cbf_q00_s2 | 1_2_yosys | 3.4 | last meaningful line 0.3 h ago (307/307 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-586364 | col_h10_r0_p1__t1 | 3_3_place_gp | 1.9 | last meaningful line 0.0 h ago (85/85 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2798618 | col_h9_r0_p3__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (131/131 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2881414 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (58/58 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-617480 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-coll_core-882705 | coll_core | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg-2020995 | kv3_hg | 3_3_place_gp | 4.0 | overflow best 0.2451 last 0.2451 rows 36 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg-424415 | kv3_hg | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (125/125 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg_v1p2-2018602 | kv3_hg_v1p2 | 3_3_place_gp | 4.0 | overflow best 0.3276 last 0.3753 rows 10 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg_v1p2-416942 | kv3_hg_v1p2 | 3_5_place_dp | 4.5 | last meaningful line 0.2 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg_v1p2-429840 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 4.5 | last meaningful line 0.8 h ago (547/547 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-3788059 | kv3_hg_v1p3__r81da466fe | 3_3_place_gp | 3.2 | overflow best 0.5439 last 0.5439 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hgi-2809261 | kv3_hgi | 2_4_floorplan_pdn | 3.7 | last meaningful line 0.8 h ago (507/507 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hgi-3408297 | kv3_hgi | 4_1_cts | 3.4 | last meaningful line 0.3 h ago (3908/3908 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-541962 | kv3_pc_v1 | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (150/150 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v12e-3575464 | kv3_pv_v12e | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.5 h ago (107/107 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pv_v12e-994888 | kv3_pv_v12e | 3_3_place_gp | 1.8 | overflow best 0.194 last 0.194 rows 37 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-965507 | ot_s81sl_leaf__t3 | 4_1_cts | 4.3 | last meaningful line 0.1 h ago (9895/9895 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.1 | overflow best 0.2996 last 0.3807 rows 469 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2966409 | ot_s81sl_leaf__t51 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-serdes__t2-2326496 | serdes__t2 | reg_fanout | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_su_c__cl92142dac-877307 | slw_su_c | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_su_c__cl92142dac-879172 | slw_su_c | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | eco2-base-484148 | eco2-base | s2close.queue | 4.5 | last meaningful line 0.2 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | layers-pv-d125-340841 | layers-pv-d125 | d2.otrun | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | layers-pv-d15-347460 | layers-pv-d15 | d2.otrun | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-487092-32699 | 487092 | 1_synth | 0.2 | last meaningful line 0.2 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-869373-12163 | 869373 | drv | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ppr-dpkit-ot_s81sl_leaf__t51-2966409-509190 | ppr-dpkit-ot_s81sl_leaf__t51-2966409 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81widen-grt-pl_col100_col_h10_r1__t1__cld01bb4ae-mM8-551187 | s81widen-grt-pl_col100_col_h10_r1__t1 | mM8.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81widen-grt-pl_col100_col_h9_r1__t1__cl49d7a23e__pv0bab1162-mM8-509510 | s81widen-grt-pl_col100_col_h9_r1__t1 | mM8.otrun | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | widen-bind-svc-x4r | widen-bind-svc-x4r | launch | 0.6 | last meaningful line 0.1 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
